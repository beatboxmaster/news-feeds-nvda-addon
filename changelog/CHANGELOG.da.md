# Ændringslog

## 2.1.0

### Nyt

- Tilføjelsen er oversat til 56 flere sprog, så folk i de lande, den dækker, kan bruge den på deres eget sprog: afrikaans, albansk, amharisk, arabisk, bengali, bokmål, bulgarsk, burmesisk, catalansk, dansk, estisk, finsk, fransk, georgisk, græsk, hebraisk, hindi, irsk, islandsk, italiensk, japansk, kasakhisk, kinesisk (forenklet), kinesisk (traditionelt, Hongkong), kinesisk (traditionelt, Taiwan), kirgisisk, koreansk, kroatisk, lettisk, litauisk, makedonsk, malajisk, mongolsk, nederlandsk, nepalesisk, persisk, polsk, portugisisk (Brasilien), portugisisk (Portugal), rumænsk, russisk, serbisk, slovakisk, slovensk, somali, spansk, svensk, tamil, thai, tjekkisk, tyrkisk, tysk, ukrainsk, ungarsk, urdu, vietnamesisk. Indonesisk er stadig tilgængeligt.
- Landenavne i indstillingen Land og i hvert lands Google News-kilde vises på dit sprog og sorteres alfabetisk efter det. Navnene kommer fra Unicode CLDR-dataene i Windows.
- Landelisten følger de alfabetiske regler for dit NVDA-sprog med den sorteringsrækkefølge, der er indbygget i Windows, så bogstaver med accenter og andre særlige bogstaver står, hvor du forventer dem.
- Tilføjelsens dokumentation er oversat til alle 57 sprog.

### Til oversættere

- Landenavne er nu en del af oversættelsesskabelonen (`locale-src/nvda.pot`) sammen med brugerfladens tekster.
- `tools/locales.py init` kender flertalsreglerne for alle ovenstående sprog.

## 2.0.0

- Omdøbt fra Indonesian Newspapers til Nyhedsfeeds med indbyggede nyhedskilder til alle lande. Vælg dit land i NVDA's indstillinger.
- Hvis du brugte Indonesian Newspapers, så fjern den efter installation af Nyhedsfeeds, da de bruger samme genvej. Dine egne kilder overføres.
