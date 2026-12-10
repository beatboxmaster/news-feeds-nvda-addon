# News Feeds for NVDA

An add-on for the [NVDA screen reader](https://www.nvaccess.org/) that lets you read the newspapers and news services of your country from a single window. It has built-in sources for every country, and you choose your country in the NVDA settings.

**[Download the latest version](https://github.com/beatboxmaster/news-feeds-nvda-addon/releases/latest)**: open the `.nvda-addon` file and NVDA asks you to confirm the installation. Requires NVDA 2024.1 or later.

## Features

- Built-in news sources for every country, plus an International choice with world news services such as the BBC, Al Jazeera, Reuters and the Associated Press.
- One window with a tree of sources and top stories, and the text of the selected story. The full article replaces the feed's summary when the source's site allows it.
- Keyword search across all stories.
- Your own RSS or Atom feeds as custom sources, shown whatever country you choose.
- Available in 57 languages. Country names are shown in your NVDA language and sorted by its alphabetical rules.

## Using it

Press NVDA+Alt+N, or choose News Feeds from the Tools submenu of the NVDA menu. Choose your country and the other options in NVDA's settings, under the News Feeds category.

The [help](addon/doc/en/readme.html) describes every control and setting, and opens in your NVDA language from the add-on's entry in the Add-on Store.

## Languages

The add-on is translated into Afrikaans, Albanian, Amharic, Arabic, Bengali, Bulgarian, Burmese, Catalan, Chinese (Simplified, Traditional for Taiwan, Traditional for Hong Kong), Croatian, Czech, Danish, Dutch, Estonian, Finnish, French, Georgian, German, Greek, Hebrew, Hindi, Hungarian, Icelandic, Indonesian, Irish, Italian, Japanese, Kazakh, Korean, Kyrgyz, Latvian, Lithuanian, Macedonian, Malay, Mongolian, Nepali, Norwegian, Persian, Polish, Portuguese (Portugal and Brazil), Romanian, Russian, Serbian, Slovak, Slovenian, Somali, Spanish, Swedish, Tamil, Thai, Turkish, Ukrainian, Urdu and Vietnamese, as well as English.

Apart from Indonesian, the translations are new and have not yet been reviewed by native speakers. Corrections are very welcome.

## Translating

Each language has three parts:

- `addon/locale/<language>/LC_MESSAGES/nvda.po`: the interface text and the country names.
- `addon/locale/<language>/manifest.ini`: the add-on's name, description and Add-on Store changelog.
- `addon/doc/<language>/readme.html`: the help.

`tools/locales.py` handles the translation files without needing GNU gettext installed:

```
python tools/locales.py extract       # writes locale-src/nvda.pot with every translatable string
python tools/locales.py init LANG     # starts a new language, such as "fr"
python tools/locales.py update        # adds new strings to every language's nvda.po
python tools/locales.py compile       # compiles each nvda.po into the nvda.mo NVDA reads
```

The country names in each `nvda.po` come from the Unicode CLDR data in Windows, and translators can change any of them.

## Building

With Python 3.8 or later:

```
python build.py
```

This compiles the translations and creates `newsFeeds-<version>.nvda-addon` from the `addon` folder. The version comes from `addon/manifest.ini`.

## Changes

See [CHANGELOG.md](CHANGELOG.md). It is also translated into every language, in the [changelog](changelog) folder.

This add-on was previously called Indonesian Newspapers. If you used it, remove Indonesian Newspapers after installing News Feeds, as both use the same shortcut. Your custom sources are carried over.

## Licence

News Feeds is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 2 of the License, or (at your option) any later version, the same terms as NVDA. See [LICENSE](LICENSE).
