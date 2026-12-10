# Registre de canvis

## 2.1.0

### Novetats

- El complement està traduït a 56 idiomes més, perquè la gent dels països que cobreix el pugui fer servir en el seu propi idioma: afrikaans, albanès, alemany, amhàric, àrab, bengalí, birmà, búlgar, català, coreà, croat, danès, eslovac, eslovè, espanyol, estonià, finès, francès, georgià, grec, hebreu, hindi, hongarès, irlandès, islandès, italià, japonès, kazakh, kirguís, letó, lituà, macedoni, malai, mongol, neerlandès, nepalès, noruec bokmål, persa, polonès, portuguès (Brasil), portuguès (Portugal), romanès, rus, serbi, somali, suec, tai, tàmil, turc, txec, ucraïnès, urdú, vietnamita, xinès (simplificat), xinès (tradicional, Hong Kong [RAE Xina]), xinès (tradicional, Taiwan). L'indonesi continua disponible.
- Els noms dels països a l'opció País, i a la font Google News de cada país, es mostren en el vostre idioma i per ordre alfabètic en aquest idioma. Aquests noms provenen de les dades Unicode CLDR de Windows.
- La llista de països segueix les regles alfabètiques de l'idioma de l'NVDA, amb l'ordre d'ordenació integrat a Windows, de manera que les lletres accentuades i altres lletres especials apareixen on les espereu.
- La documentació del complement està traduïda als 57 idiomes.

### Per als traductors

- Els noms dels països ara formen part de la plantilla de traducció (`locale-src/nvda.pot`), juntament amb les cadenes de la interfície.
- `tools/locales.py init` coneix les regles de plural de tots els idiomes anteriors.

## 2.0.0

- Canvi de nom d'Indonesian Newspapers a Canals de notícies, amb fonts de notícies integrades per a cada país. Trieu el vostre país a la configuració de l'NVDA.
- Si fèieu servir Indonesian Newspapers, elimineu-lo després d'instal·lar Canals de notícies, ja que tots dos fan servir la mateixa drecera. Les vostres fonts personalitzades es conserven.
