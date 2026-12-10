# -*- coding: utf-8 -*-
# Translations of the add-on, without needing GNU gettext installed.
#   python tools\locales.py extract       writes locale-src\nvda.pot with every translatable string of the add-on
#   python tools\locales.py init LANG     starts addon\locale\LANG\LC_MESSAGES\nvda.po for a new language, such as "id"
#   python tools\locales.py update        adds the new strings of the add-on to each addon\locale\<lang>\LC_MESSAGES\nvda.po
#   python tools\locales.py compile       compiles each nvda.po into the nvda.mo NVDA reads
# The build script runs compile before packaging.
# Strings are found in calls to _() and ngettext(), and in N_(), which marks text translated later with _().

import ast
import os
import re
import struct
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = os.path.join(ROOT, "addon", "globalPlugins")
LOCALE = os.path.join(ROOT, "addon", "locale")
POT = os.path.join(ROOT, "locale-src", "nvda.pot")

# The plural rule of each language a new translation may be started for.
_SLAVIC = "nplurals=3; plural=(n%10==1 && n%100!=11 ? 0 : n%10>=2 && n%10<=4 && (n%100<10 || n%100>=20) ? 1 : 2);"
PLURAL_FORMS = {
	"af_ZA": "nplurals=2; plural=(n != 1);",
	"am": "nplurals=2; plural=(n > 1);",
	"ar": "nplurals=6; plural=(n==0 ? 0 : n==1 ? 1 : n==2 ? 2 : n%100>=3 && n%100<=10 ? 3 : n%100>=11 ? 4 : 5);",
	"bg": "nplurals=2; plural=(n != 1);",
	"bn": "nplurals=2; plural=(n != 1);",
	"ca": "nplurals=2; plural=(n != 1);",
	"cs": "nplurals=3; plural=(n==1) ? 0 : (n>=2 && n<=4) ? 1 : 2;",
	"da": "nplurals=2; plural=(n != 1);",
	"de": "nplurals=2; plural=(n != 1);",
	"el": "nplurals=2; plural=(n != 1);",
	"es": "nplurals=2; plural=(n != 1);",
	"et": "nplurals=2; plural=(n != 1);",
	"fa": "nplurals=2; plural=(n > 1);",
	"fi": "nplurals=2; plural=(n != 1);",
	"fr": "nplurals=2; plural=(n > 1);",
	"ga": "nplurals=5; plural=(n==1 ? 0 : n==2 ? 1 : n<7 ? 2 : n<11 ? 3 : 4);",
	"he": "nplurals=2; plural=(n != 1);",
	"hi": "nplurals=2; plural=(n != 1);",
	"hr": _SLAVIC,
	"hu": "nplurals=2; plural=(n != 1);",
	"id": "nplurals=1; plural=0;",
	"is": "nplurals=2; plural=(n%10!=1 || n%100==11);",
	"it": "nplurals=2; plural=(n != 1);",
	"ja": "nplurals=1; plural=0;",
	"ka": "nplurals=2; plural=(n != 1);",
	"kk": "nplurals=2; plural=(n != 1);",
	"ko": "nplurals=1; plural=0;",
	"ky": "nplurals=2; plural=(n != 1);",
	"lt": "nplurals=3; plural=(n%10==1 && n%100!=11 ? 0 : n%10>=2 && (n%100<10 || n%100>=20) ? 1 : 2);",
	"lv": "nplurals=3; plural=(n%10==1 && n%100!=11 ? 0 : n != 0 ? 1 : 2);",
	"mk": "nplurals=2; plural=(n%10==1 && n%100!=11 ? 0 : 1);",
	"mn": "nplurals=2; plural=(n != 1);",
	"ms": "nplurals=1; plural=0;",
	"my": "nplurals=1; plural=0;",
	"nb_NO": "nplurals=2; plural=(n != 1);",
	"ne": "nplurals=2; plural=(n != 1);",
	"nl": "nplurals=2; plural=(n != 1);",
	"pl": "nplurals=3; plural=(n==1 ? 0 : n%10>=2 && n%10<=4 && (n%100<10 || n%100>=20) ? 1 : 2);",
	"pt_BR": "nplurals=2; plural=(n > 1);",
	"pt_PT": "nplurals=2; plural=(n != 1);",
	"ro": "nplurals=3; plural=(n==1 ? 0 : (n==0 || (n%100 > 0 && n%100 < 20)) ? 1 : 2);",
	"ru": _SLAVIC,
	"sk": "nplurals=3; plural=(n==1) ? 0 : (n>=2 && n<=4) ? 1 : 2;",
	"sl": "nplurals=4; plural=(n%100==1 ? 0 : n%100==2 ? 1 : n%100==3 || n%100==4 ? 2 : 3);",
	"so": "nplurals=2; plural=(n != 1);",
	"sq": "nplurals=2; plural=(n != 1);",
	"sr": _SLAVIC,
	"sv": "nplurals=2; plural=(n != 1);",
	"ta": "nplurals=2; plural=(n != 1);",
	"th": "nplurals=1; plural=0;",
	"tr": "nplurals=2; plural=(n > 1);",
	"uk": _SLAVIC,
	"ur": "nplurals=2; plural=(n != 1);",
	"vi": "nplurals=1; plural=0;",
	"zh_CN": "nplurals=1; plural=0;",
	"zh_HK": "nplurals=1; plural=0;",
	"zh_TW": "nplurals=1; plural=0;",
}


def projectName():
	with open(os.path.join(ROOT, "addon", "manifest.ini"), encoding="utf-8") as f:
		match = re.search(r"^name\s*=\s*(\S+)", f.read(), re.M)
	return match.group(1) if match else "addon"


# Reading the source

def _strings():
	"""[(msgid, plural or None, [comments], [references])] in the order they first appear."""
	found = {}
	for folder, dirs, files in os.walk(SOURCE):
		dirs[:] = [d for d in dirs if d != "__pycache__"]
		for name in sorted(files):
			if not name.endswith(".py"):
				continue
			path = os.path.join(folder, name)
			with open(path, encoding="utf-8-sig") as f:
				text = f.read()
			lines = text.splitlines()
			reference = os.path.relpath(path, ROOT).replace("\\", "/")
			for node in ast.walk(ast.parse(text)):
				if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Name):
					continue
				args = node.args
				if node.func.id in ("_", "N_") and len(args) == 1 and isinstance(args[0], ast.Constant):
					msgid, plural = args[0].value, None
				elif node.func.id == "ngettext" and len(args) == 3 and all(isinstance(a, ast.Constant) for a in args[:2]):
					msgid, plural = args[0].value, args[1].value
				else:
					continue
				if not isinstance(msgid, str):
					continue
				entry = found.setdefault(msgid, [msgid, plural, [], []])
				entry[3].append("%s:%d" % (reference, node.lineno))
				comment = _comment(lines, node.lineno)
				if comment and comment not in entry[2]:
					entry[2].append(comment)

	def place(entry):
		path, line = entry[3][0].rsplit(":", 1)
		return path, int(line)

	return sorted(found.values(), key=place)


def _comment(lines, lineno):
	"""The "Translators:" comment just above a line, if any."""
	collected = []
	index = lineno - 2
	while index >= 0 and lines[index].strip().startswith("#"):
		collected.insert(0, lines[index].strip().lstrip("#").strip())
		index -= 1
	for i, line in enumerate(collected):
		if line.startswith("Translators:"):
			return " ".join(collected[i:])
	return None


# The .po format

def _quote(text):
	text = text.replace("\\", "\\\\").replace('"', '\\"').replace("\t", "\\t").replace("\n", "\\n")
	return '"%s"' % text


def _unquote(text):
	text = text.strip()[1:-1]
	out = []
	i = 0
	while i < len(text):
		ch = text[i]
		if ch == "\\" and i + 1 < len(text):
			nxt = text[i + 1]
			out.append({"n": "\n", "t": "\t", '"': '"', "\\": "\\"}.get(nxt, nxt))
			i += 2
		else:
			out.append(ch)
			i += 1
	return "".join(out)


def readPo(path):
	"""{msgid: (plural or None, [msgstr, ...])} and the header text."""
	entries = {}
	header = ""
	current = {}
	key = None

	def finish():
		if "msgid" in current:
			strs = [current[k] for k in sorted(k for k in current if k.startswith("msgstr"))]
			if current["msgid"] == "":
				nonlocal header
				header = strs[0] if strs else ""
			else:
				entries[current["msgid"]] = (current.get("msgid_plural"), strs)
		current.clear()

	with open(path, encoding="utf-8") as f:
		for line in f:
			line = line.strip()
			if not line or line.startswith("#"):
				if not line and current:
					finish()
				continue
			if line.startswith('"'):
				current[key] += _unquote(line)
				continue
			word, rest = line.split(None, 1)
			if word == "msgid" and "msgid" in current:
				finish()
			if word.startswith("msgstr["):
				word = "msgstr%02d" % int(word[7:-1])
			key = word
			current[key] = _unquote(rest)
	finish()
	return entries, header


def _writeEntry(out, comments, references, msgid, plural, strs, nplurals):
	for comment in comments:
		out.append("#. %s" % comment)
	for reference in references:
		out.append("#: %s" % reference)
	if "{" in msgid:
		out.append("#, python-brace-format")
	out.append("msgid %s" % _quote(msgid))
	if plural is None:
		out.append("msgstr %s" % _quote(strs[0] if strs else ""))
	else:
		out.append("msgid_plural %s" % _quote(plural))
		for n in range(nplurals):
			out.append("msgstr[%d] %s" % (n, _quote(strs[n] if n < len(strs) else "")))
	out.append("")


def _header(language, pluralForms):
	return (
		"Project-Id-Version: %s\n"
		"Language: %s\n"
		"MIME-Version: 1.0\n"
		"Content-Type: text/plain; charset=UTF-8\n"
		"Content-Transfer-Encoding: 8bit\n"
		"Plural-Forms: %s\n" % (projectName(), language, pluralForms)
	)


def extract():
	out = ['msgid ""', 'msgstr ""']
	out.extend(_quote(line + "\n") for line in _header("", "nplurals=2; plural=(n != 1);").rstrip("\n").split("\n"))
	out.append("")
	strings = _strings()
	for msgid, plural, comments, references in strings:
		_writeEntry(out, comments, references, msgid, plural, [], 2)
	os.makedirs(os.path.dirname(POT), exist_ok=True)
	with open(POT, "w", encoding="utf-8", newline="\n") as f:
		f.write("\n".join(out))
	print("%d strings written to %s" % (len(strings), POT))


def _nplurals(header):
	for line in header.split("\n"):
		if line.lower().startswith("plural-forms:"):
			for part in line.split(";"):
				if "nplurals" in part:
					return int(part.split("=")[1])
	return 2


def poPath(language):
	return os.path.join(LOCALE, language, "LC_MESSAGES", "nvda.po")


def writePo(path, header, translations):
	"""Writes a language's .po with the strings of the add-on, in their order, and the translations given."""
	nplurals = _nplurals(header)
	out = ['msgid ""', 'msgstr ""']
	out.extend(_quote(line + "\n") for line in header.rstrip("\n").split("\n"))
	out.append("")
	for msgid, plural, comments, references in _strings():
		strs = translations.get(msgid, (None, []))[1]
		_writeEntry(out, comments, references, msgid, plural, strs, nplurals)
	os.makedirs(os.path.dirname(path), exist_ok=True)
	with open(path, "w", encoding="utf-8", newline="\n") as f:
		f.write("\n".join(out))


def init(language, pluralForms=None):
	path = poPath(language)
	if os.path.exists(path):
		print("%s already exists; use update instead." % path)
		return
	pluralForms = pluralForms or PLURAL_FORMS.get(language) or "nplurals=2; plural=(n != 1);"
	writePo(path, _header(language, pluralForms), {})
	print("Created", path)


def update():
	for language in sorted(os.listdir(LOCALE)):
		path = poPath(language)
		if os.path.isfile(path):
			entries, header = readPo(path)
			writePo(path, header, entries)
			print("Updated", path)


# The .mo format

def compileMo(po, mo):
	entries, header = readPo(po)
	messages = {"": header}
	for msgid, (plural, strs) in entries.items():
		if not any(strs):
			continue
		if plural is None:
			messages[msgid] = strs[0]
		else:
			messages[msgid + "\0" + plural] = "\0".join(strs)
	keys = sorted(messages)
	ids = b""
	strs = b""
	offsets = []
	for key in keys:
		k = key.encode("utf-8")
		v = messages[key].encode("utf-8")
		offsets.append((len(ids), len(k), len(strs), len(v)))
		ids += k + b"\0"
		strs += v + b"\0"
	count = len(keys)
	keyStart = 7 * 4 + 16 * count
	valueStart = keyStart + len(ids)
	table = []
	for idOffset, idLength, strOffset, strLength in offsets:
		table.append((idLength, keyStart + idOffset, strLength, valueStart + strOffset))
	output = struct.pack("Iiiiiii", 0x950412DE, 0, count, 7 * 4, 7 * 4 + count * 8, 0, 0)
	output += b"".join(struct.pack("ii", length, offset) for length, offset, _, _ in table)
	output += b"".join(struct.pack("ii", length, offset) for _, _, length, offset in table)
	output += ids + strs
	with open(mo, "wb") as f:
		f.write(output)
	return len(messages) - 1


def compileAll():
	if not os.path.isdir(LOCALE):
		return
	for language in sorted(os.listdir(LOCALE)):
		po = poPath(language)
		if os.path.isfile(po):
			count = compileMo(po, po[:-3] + ".mo")
			print("%s: %d translations" % (language, count))


if __name__ == "__main__":
	command = sys.argv[1] if len(sys.argv) > 1 else "compile"
	if command == "init":
		init(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
	else:
		{"extract": extract, "update": update, "compile": compileAll}[command]()
