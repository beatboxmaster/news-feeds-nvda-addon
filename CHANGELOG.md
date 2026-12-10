# Changelog

This changelog is also available in every language the add-on supports, in the `changelog` folder (`CHANGELOG.<language>.md`).

## 2.1.0

### New

- The add-on is translated into 56 more languages, so people in the countries it covers can use it in their own language: Afrikaans, Albanian, Amharic, Arabic, Bengali, Bulgarian, Burmese, Catalan, Chinese (Simplified, Traditional for Taiwan, Traditional for Hong Kong), Croatian, Czech, Danish, Dutch, Estonian, Finnish, French, Georgian, German, Greek, Hebrew, Hindi, Hungarian, Icelandic, Irish, Italian, Japanese, Kazakh, Korean, Kyrgyz, Latvian, Lithuanian, Macedonian, Malay, Mongolian, Nepali, Norwegian, Persian, Polish, Portuguese (Portugal and Brazil), Romanian, Russian, Serbian, Slovak, Slovenian, Somali, Spanish, Swedish, Tamil, Thai, Turkish, Ukrainian, Urdu and Vietnamese. Indonesian remains available.
- Country names in the Country setting, and in each country's Google News source, are shown in your language and sorted alphabetically in it. The names come from the Unicode CLDR data in Windows.
- The Country list follows the alphabetical rules of your NVDA language, using the sort order built into Windows, so accented and other special letters are placed where you expect them: in German, for example, Dänemark comes before Deutschland, and in Swedish, Österrike comes after Zimbabwe.
- The add-on's documentation is translated into all 57 languages.

### For translators

- Country names are now part of the translation template (`locale-src/nvda.pot`), alongside the interface strings.
- `tools/locales.py init` knows the plural rules of every language above.

## 2.0.0

- Renamed from Indonesian Newspapers to News Feeds, with built-in news sources for every country. Choose your country in the NVDA settings.
- If you used Indonesian Newspapers, remove it after installing News Feeds, as both use the same shortcut. Your custom sources are carried over.
