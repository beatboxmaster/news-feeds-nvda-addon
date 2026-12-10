# Endringslogg

## 2.1.0

### Nytt

- Tillegget er oversatt til 56 flere språk, slik at folk i landene det dekker kan bruke det på sitt eget språk: afrikaans, albansk, amharisk, arabisk, bengali, bulgarsk, burmesisk, dansk, estisk, finsk, fransk, georgisk, gresk, hebraisk, hindi, irsk, islandsk, italiensk, japansk, kasakhisk, katalansk, kinesisk (forenklet), kinesisk (tradisjonell, Hongkong), kinesisk (tradisjonell, Taiwan), kirgisisk, koreansk, kroatisk, latvisk, litauisk, makedonsk, malayisk, mongolsk, nederlandsk, nepali, norsk bokmål, persisk, polsk, portugisisk (Brasil), portugisisk (Portugal), rumensk, russisk, serbisk, slovakisk, slovensk, somali, spansk, svensk, tamil, thai, tsjekkisk, tyrkisk, tysk, ukrainsk, ungarsk, urdu, vietnamesisk. Indonesisk er fortsatt tilgjengelig.
- Landnavn i innstillingen Land, og i hvert lands Google News-kilde, vises på ditt språk og sorteres alfabetisk etter det. Navnene kommer fra Unicode CLDR-dataene i Windows.
- Landlisten følger de alfabetiske reglene for NVDA-språket ditt, med sorteringsrekkefølgen som er innebygd i Windows, slik at bokstaver med aksenter og andre spesielle bokstaver står der du venter dem.
- Tilleggets dokumentasjon er oversatt til alle 57 språk.

### For oversettere

- Landnavn er nå en del av oversettelsesmalen (`locale-src/nvda.pot`), sammen med strengene i grensesnittet.
- `tools/locales.py init` kjenner flertallsreglene for alle språkene ovenfor.

## 2.0.0

- Omdøpt fra Indonesian Newspapers til Nyhetsstrømmer, med innebygde nyhetskilder for alle land. Velg landet ditt i NVDA-innstillingene.
- Hvis du brukte Indonesian Newspapers, fjern det etter at du har installert Nyhetsstrømmer, siden begge bruker samme hurtigtast. Dine egne kilder blir overført.
