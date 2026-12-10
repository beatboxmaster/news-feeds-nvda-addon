# News Feeds add-on for NVDA
# The news sources to read, and the add-on's configuration.

import json
import os

import config
import globalVars
from logHandler import log

from . import countries
from . import feeds

CONFIG_SECTION = "newsFeeds"
MIN_ITEMS = 5
MAX_ITEMS = 200
# The country setting's value when the country is taken from the Windows region settings.
AUTOMATIC = "auto"

config.conf.spec[CONFIG_SECTION] = {
	"country": "string(default=%s)" % AUTOMATIC,
	"includeInternational": "boolean(default=False)",
	"refreshOnOpen": "boolean(default=True)",
	"itemsPerFeed": "integer(default=30, min=%d, max=%d)" % (MIN_ITEMS, MAX_ITEMS),
	"topStories": "integer(default=30, min=%d, max=%d)" % (MIN_ITEMS, MAX_ITEMS),
	"useBuiltInSources": "boolean(default=True)",
}


def getSetting(name):
	return config.conf[CONFIG_SECTION][name]


def setSetting(name, value):
	config.conf[CONFIG_SECTION][name] = value


def getCountry():
	"""The country whose news sources are shown."""
	country = countries.getCountry(getSetting("country"))
	if country is None:
		country = countries.getCountry(countries.detectCountry())
	return country


def _customSourcesPath():
	return os.path.join(globalVars.appArgs.configPath, "newsFeeds.json")


def _oldCustomSourcesPath():
	# Where the custom sources were kept when the add-on was called Indonesian Newspapers.
	return os.path.join(globalVars.appArgs.configPath, "indonesianNewspapers.json")


def loadCustomSources():
	"""Returns the custom sources as a list of (name, url) tuples."""
	path = _customSourcesPath()
	if not os.path.exists(path) and os.path.exists(_oldCustomSourcesPath()):
		path = _oldCustomSourcesPath()
	try:
		with open(path, "r", encoding="utf-8") as f:
			data = json.load(f)
		return [(str(item["name"]), str(item["url"])) for item in data["sources"]]
	except FileNotFoundError:
		return []
	except Exception:
		log.error("News Feeds: could not read the custom sources", exc_info=True)
		return []


def saveCustomSources(sources):
	data = {"sources": [{"name": name, "url": url} for name, url in sources]}
	with open(_customSourcesPath(), "w", encoding="utf-8") as f:
		json.dump(data, f, ensure_ascii=False, indent="\t")


def getActiveSources():
	"""Returns the sources to fetch: the built-in ones (unless turned off) followed by the custom ones."""
	custom = loadCustomSources()
	country = getCountry()
	feeds.acceptLanguage = countries.acceptLanguage(country.language)
	# The built-in sources can only be turned off while there are custom sources to show instead.
	if custom and not getSetting("useBuiltInSources"):
		return custom
	builtIn = country.getSources()
	if getSetting("includeInternational") and country.code != countries.INTERNATIONAL:
		known = {url for name, url in builtIn}
		international = countries.getCountry(countries.INTERNATIONAL).getSources()
		builtIn += [source for source in international if source[1] not in known]
	return builtIn + custom
