# News Feeds add-on for NVDA
# Feed downloading and parsing. This module does not depend on NVDA.

import gzip
import json
import re
import ssl
import urllib.error
import urllib.request
import zlib
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from email.utils import parsedate_to_datetime
from html.parser import HTMLParser
from xml.etree import ElementTree

TIMEOUT = 12
RETRIES = 1
MAX_WORKERS = 16
MAX_DOWNLOAD = 8 * 1024 * 1024
USER_AGENT = (
	"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
	"(KHTML, like Gecko) Chrome/126.0 Safari/537.36"
)
# An article shorter than this is assumed to be a failed extraction.
MIN_ARTICLE_LENGTH = 300
# The languages asked of news sites, set to the language of the chosen country.
acceptLanguage = "en, *;q=0.5"

_sslContext = None


def _getSslContext():
	global _sslContext
	if _sslContext is None:
		context = ssl.create_default_context()
		try:
			# NVDA ships certifi; the Windows store alone is sometimes missing root certificates.
			import certifi
			context.load_verify_locations(certifi.where())
		except Exception:
			pass
		_sslContext = context
	return _sslContext


def download(url):
	"""Downloads a URL and returns its content as text."""
	request = urllib.request.Request(url, headers={
		"User-Agent": USER_AGENT,
		"Accept": "application/rss+xml, application/atom+xml, application/xml, text/xml, text/html, */*",
		"Accept-Language": acceptLanguage,
		"Accept-Encoding": "gzip, deflate",
	})
	for attempt in range(RETRIES + 1):
		try:
			with urllib.request.urlopen(request, timeout=TIMEOUT, context=_getSslContext()) as response:
				data = response.read(MAX_DOWNLOAD)
				encoding = (response.headers.get("Content-Encoding") or "").lower()
				charset = response.headers.get_content_charset()
			break
		except urllib.error.HTTPError:
			raise
		except OSError:
			# Timeouts and dropped connections are common with these servers and usually pass on a retry.
			if attempt == RETRIES:
				raise
	if encoding == "gzip" or data[:2] == b"\x1f\x8b":
		data = gzip.decompress(data)
	elif encoding == "deflate":
		try:
			data = zlib.decompress(data)
		except zlib.error:
			data = zlib.decompress(data, -zlib.MAX_WBITS)
	# Nearly everything is UTF-8, including feeds that declare something else.
	try:
		return data.decode("utf-8")
	except UnicodeDecodeError:
		pass
	if not charset:
		match = re.search(rb"""(?:encoding|charset)=["']?([\w-]+)""", data[:2048])
		charset = match.group(1).decode("ascii", "ignore") if match else "utf-8"
	if charset.lower() in ("us-ascii", "ascii"):
		charset = "utf-8"
	try:
		return data.decode(charset, "replace")
	except LookupError:
		return data.decode("utf-8", "replace")


class Story:

	def __init__(self, source, title, link="", summary="", published=None):
		self.source = source
		self.title = title
		self.link = link
		self.summary = summary
		self.published = published
		# Filled in on demand by fetchArticle.
		self.fullText = None

	def matches(self, words):
		haystack = ("%s\n%s" % (self.title, self.summary)).casefold()
		return all(word in haystack for word in words)

	def formatDate(self):
		if not self.published:
			return ""
		try:
			published = self.published.astimezone() if self.published.tzinfo else self.published
			return published.strftime("%Y-%m-%d %H:%M")
		except (OverflowError, OSError, ValueError):
			return ""


class FeedResult:

	def __init__(self, name, url, stories=None, error=None):
		self.name = name
		self.url = url
		self.stories = stories or []
		self.error = error


_BLOCK_TAGS = frozenset((
	"p", "div", "br", "li", "tr", "h1", "h2", "h3", "h4", "h5", "h6",
	"blockquote", "section", "article", "ul", "ol", "table", "figcaption",
))
_SKIP_TAGS = frozenset(("script", "style", "noscript", "template", "svg", "iframe"))
_VOID_TAGS = frozenset((
	"area", "base", "br", "col", "embed", "hr", "img", "input",
	"link", "meta", "param", "source", "track", "wbr",
))


def _tidy(text):
	lines = (re.sub(r"[ \t\r\f\v\xa0]+", " ", line).strip() for line in text.split("\n"))
	return "\n".join(line for line in lines if line)


class _TextExtractor(HTMLParser):
	"""Converts an HTML fragment to plain text, one block per line."""

	def __init__(self):
		super().__init__(convert_charrefs=True)
		self._parts = []
		self._skip = 0

	def handle_starttag(self, tag, attrs):
		if tag in _SKIP_TAGS:
			self._skip += 1
		elif tag in _BLOCK_TAGS:
			self._parts.append("\n")

	def handle_endtag(self, tag):
		if tag in _SKIP_TAGS:
			self._skip = max(0, self._skip - 1)
		elif tag in _BLOCK_TAGS:
			self._parts.append("\n")

	def handle_data(self, data):
		if not self._skip:
			self._parts.append(data.replace("\n", " "))

	def getText(self):
		return _tidy("".join(self._parts))


def htmlToText(markup):
	if not markup:
		return ""
	if "<" not in markup and "&" not in markup:
		return _tidy(markup)
	parser = _TextExtractor()
	try:
		parser.feed(markup)
		parser.close()
	except Exception:
		return _tidy(re.sub(r"<[^>]+>", " ", markup))
	return parser.getText()


def _localName(tag):
	if not isinstance(tag, str):
		return ""
	return tag.rsplit("}", 1)[-1].lower()


def _parseDate(text):
	if not text:
		return None
	text = text.strip()
	try:
		return parsedate_to_datetime(text)
	except (TypeError, ValueError, IndexError):
		pass
	try:
		return datetime.fromisoformat(text.replace("Z", "+00:00"))
	except ValueError:
		return None


def _parseXml(text):
	# Some feeds start with whitespace or junk before the XML declaration.
	start = text.find("<")
	if start > 0:
		text = text[start:]
	# The text is re-encoded as UTF-8 below, so the declared encoding no longer applies.
	text = re.sub(r"^<\?xml[^>]*\?>", "", text)
	if text[:15].lower().startswith(("<!doctype html", "<html")):
		raise ValueError("This address is a web page, not an RSS or Atom feed")
	try:
		return ElementTree.fromstring(text.encode("utf-8"))
	except ElementTree.ParseError:
		# Retry without the control characters and bare ampersands that commonly break feeds.
		text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", text)
		text = re.sub(r"&(?!#?\w+;)", "&amp;", text)
		return ElementTree.fromstring(text.encode("utf-8"))


def parseFeed(text, sourceName, maxItems):
	"""Parses RSS 2.0, RSS 1.0 (RDF) or Atom text into a list of stories."""
	root = _parseXml(text)
	stories = []
	for element in root.iter():
		if _localName(element.tag) not in ("item", "entry"):
			continue
		fields = {}
		link = ""
		for child in element:
			name = _localName(child.tag)
			if name == "link":
				href = child.get("href")
				if href:
					# Atom: prefer the link to the article itself.
					if child.get("rel", "alternate") == "alternate" or not link:
						link = href.strip()
				elif child.text and not link:
					link = child.text.strip()
			elif name == "encoded":
				fields["content"] = child.text or ""
			elif name == "content" and child.get("url") is None:
				# Atom content; media:content has a url attribute and no text.
				fields.setdefault("content", "".join(child.itertext()))
			elif name not in fields:
				fields[name] = "".join(child.itertext()) if len(child) else (child.text or "")
		title = htmlToText(fields.get("title", ""))
		title = title.replace("\n", " ")
		if not title:
			continue
		summary = htmlToText(fields.get("description") or fields.get("summary") or "")
		content = htmlToText(fields.get("content", ""))
		if len(content) > len(summary):
			summary = content
		if not link:
			guid = (fields.get("guid") or fields.get("id") or "").strip()
			if guid.startswith(("http://", "https://")):
				link = guid
		published = _parseDate(
			fields.get("pubdate") or fields.get("published") or fields.get("updated") or fields.get("date")
		)
		stories.append(Story(sourceName, title, link, summary, published))
		if len(stories) >= maxItems:
			break
	return stories


def fetchFeed(name, url, maxItems):
	try:
		return FeedResult(name, url, parseFeed(download(url), name, maxItems))
	except Exception as e:
		return FeedResult(name, url, error=str(e) or type(e).__name__)


def fetchAll(sources, maxItems):
	"""Fetches all sources in parallel.
	@param sources: a list of (name, url) tuples.
	@return: a list of FeedResult in the same order as sources.
	"""
	if not sources:
		return []
	with ThreadPoolExecutor(max_workers=min(MAX_WORKERS, len(sources))) as executor:
		return list(executor.map(lambda source: fetchFeed(source[0], source[1], maxItems), sources))


def topStories(results, count):
	"""Picks the leading stories of every source in turn, so that no single newspaper dominates."""
	stories = []
	seen = set()
	rank = 0
	while len(stories) < count:
		added = False
		for result in results:
			if rank >= len(result.stories):
				continue
			added = True
			story = result.stories[rank]
			key = story.link or story.title
			if key in seen:
				continue
			seen.add(key)
			stories.append(story)
			if len(stories) >= count:
				break
		if not added:
			break
		rank += 1
	return stories


_CONTAINER_TAGS = frozenset(("div", "article", "section", "main", "td", "body"))
_IGNORED_CONTAINERS = frozenset(("nav", "footer", "aside", "header", "form", "figure", "button", "select"))
# Tags that do not interrupt a paragraph.
_INLINE_TAGS = frozenset((
	"a", "abbr", "b", "bdi", "bdo", "cite", "code", "del", "dfn", "em", "font", "i", "ins", "kbd",
	"mark", "q", "s", "small", "span", "strike", "strong", "sub", "sup", "time", "u", "var",
))
# How much of a paragraph's length counts for its parent container, grandparent and so on.
# Counting ancestors too finds the article when a site wraps every paragraph in a container of its own.
_ANCESTOR_WEIGHTS = (1.0, 0.5, 0.25)
# Paragraphs shorter than this are usually menus, captions or bylines, and do not count as article text.
_MIN_PARAGRAPH_LENGTH = 60
# Related-article links and advertising markers that news sites put between paragraphs.
_NOISE = re.compile(
	r"^(baca juga|baca selengkapnya|baca berita|lihat juga|simak juga|simak video|"
	r"advertisement|scroll to continue|gabung|ikuti kami|follow|dapatkan update|"
	r"halaman selanjutnya|pilihan editor|also read|read also|read more|"
	r"jangan sampai ketinggalan|lire aussi|à lire aussi|lesen sie auch|mehr zum thema|"
	r"lee también|leer más|leia também|leggi anche|lees ook|czytaj też|читайте также)\b",
	re.IGNORECASE,
)


class _ArticleExtractor(HTMLParser):
	"""Collects the paragraphs of a page along with the containers they are in.
	A paragraph is any run of text between block-level tags or line breaks,
	as many sites separate paragraphs with line breaks rather than paragraph tags.
	"""

	def __init__(self):
		super().__init__(convert_charrefs=True)
		# Each entry is (tag, container id or None).
		self._stack = []
		self._nextId = 0
		self._skip = 0
		self._ignored = 0
		self._links = 0
		self._current = []
		self._linkLength = 0
		# List of (tuple of ancestor container ids, text).
		self.paragraphs = []

	def _endParagraph(self):
		text = _tidy("".join(self._current).replace("\n", " "))
		linkLength = self._linkLength
		self._current = []
		self._linkLength = 0
		# Text that is mostly links is navigation or a list of related articles.
		if not text or self._ignored or linkLength * 2 > len(text):
			return
		containers = tuple(containerId for tag, containerId in self._stack if containerId is not None)
		if containers:
			self.paragraphs.append((containers, text))

	def handle_starttag(self, tag, attrs):
		if tag not in _INLINE_TAGS:
			self._endParagraph()
		if tag in _VOID_TAGS:
			return
		if tag in _SKIP_TAGS:
			self._skip += 1
		elif tag in _IGNORED_CONTAINERS:
			self._ignored += 1
		elif tag == "a":
			self._links += 1
		containerId = None
		if tag in _CONTAINER_TAGS:
			containerId = self._nextId
			self._nextId += 1
		self._stack.append((tag, containerId))

	def handle_endtag(self, tag):
		if tag not in _INLINE_TAGS:
			self._endParagraph()
		for index in range(len(self._stack) - 1, -1, -1):
			if self._stack[index][0] == tag:
				break
		else:
			return
		# Also close any tags that were left open inside this one.
		for closed, containerId in self._stack[index:]:
			if closed in _SKIP_TAGS:
				self._skip = max(0, self._skip - 1)
			elif closed in _IGNORED_CONTAINERS:
				self._ignored = max(0, self._ignored - 1)
			elif closed == "a":
				self._links = max(0, self._links - 1)
		del self._stack[index:]

	def handle_data(self, data):
		if self._skip:
			return
		self._current.append(data)
		if self._links:
			self._linkLength += len(data.strip())

	def close(self):
		super().close()
		self._endParagraph()


def _findArticleBody(data):
	if isinstance(data, dict):
		body = data.get("articleBody")
		if isinstance(body, str) and body.strip():
			return body
		data = list(data.values())
	if isinstance(data, list):
		for item in data:
			body = _findArticleBody(item)
			if body:
				return body
	return ""


def _extractStructuredArticle(markup):
	"""Returns the article text that some sites embed as structured data for search engines."""
	pattern = r"""<script[^>]+type=["']application/ld\+json["'][^>]*>(.*?)</script>"""
	for match in re.finditer(pattern, markup, re.IGNORECASE | re.DOTALL):
		try:
			body = _findArticleBody(json.loads(match.group(1), strict=False))
		except ValueError:
			continue
		if body:
			return htmlToText(body)
	return ""


def extractArticle(markup):
	"""Returns the main text of an article page, or an empty string if it could not be found."""
	parser = _ArticleExtractor()
	try:
		parser.feed(markup)
		parser.close()
	except Exception:
		pass
	paragraphs = [(containers, text) for containers, text in parser.paragraphs if not _NOISE.match(text)]
	scores = {}
	for containers, text in paragraphs:
		if len(text) < _MIN_PARAGRAPH_LENGTH:
			continue
		for containerId, weight in zip(reversed(containers), _ANCESTOR_WEIGHTS):
			scores[containerId] = scores.get(containerId, 0) + len(text) * weight
	article = ""
	if scores:
		# The article body is the container holding the most paragraph text.
		best = max(scores, key=scores.get)
		lines = []
		for containers, text in paragraphs:
			if best in containers and (not lines or lines[-1] != text):
				lines.append(text)
		article = "\n\n".join(lines)
	if len(article) < MIN_ARTICLE_LENGTH:
		article = _extractStructuredArticle(markup)
	return article if len(article) >= MIN_ARTICLE_LENGTH else ""


def fetchArticle(story):
	"""Downloads the full text of a story. Returns an empty string when it is unavailable."""
	if not story.link.startswith(("http://", "https://")):
		return ""
	try:
		return extractArticle(download(story.link))
	except Exception:
		return ""
