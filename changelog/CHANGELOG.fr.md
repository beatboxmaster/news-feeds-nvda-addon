# Journal des modifications

## 2.1.0

### Nouveautés

- Le module est traduit en 56 langues supplémentaires, afin que les habitants des pays qu'il couvre puissent l'utiliser dans leur propre langue : afrikaans, albanais, allemand, amharique, arabe, bengali, birman, bulgare, catalan, chinois (simplifié), chinois (traditionnel, Hong Kong), chinois (traditionnel, Taïwan), coréen, croate, danois, espagnol, estonien, finnois, français, géorgien, grec, hébreu, hindi, hongrois, irlandais, islandais, italien, japonais, kazakh, kirghize, letton, lituanien, macédonien, malais, mongol, néerlandais, népalais, norvégien bokmål, ourdou, persan, polonais, portugais (Brésil), portugais (Portugal), roumain, russe, serbe, slovaque, slovène, somali, suédois, tamoul, tchèque, thaï, turc, ukrainien, vietnamien. L'indonésien reste disponible.
- Les noms des pays dans le paramètre Pays, et dans la source Google News de chaque pays, sont affichés dans votre langue et triés par ordre alphabétique dans celle-ci. Ces noms proviennent des données Unicode CLDR de Windows.
- La liste des pays suit les règles alphabétiques de la langue de NVDA, grâce à l'ordre de tri intégré à Windows, afin que les lettres accentuées et les autres lettres particulières se trouvent là où vous les attendez.
- La documentation du module est traduite dans les 57 langues.

### Pour les traducteurs

- Les noms des pays font désormais partie du modèle de traduction (`locale-src/nvda.pot`), avec les chaînes de l'interface.
- `tools/locales.py init` connaît les règles de pluriel de toutes les langues ci-dessus.

## 2.0.0

- Renommé d'Indonesian Newspapers en Fils d'actualités, avec des sources d'information intégrées pour chaque pays. Choisissez votre pays dans les paramètres de NVDA.
- Si vous utilisiez Indonesian Newspapers, supprimez-le après avoir installé Fils d'actualités, car les deux utilisent le même raccourci. Vos sources personnalisées sont conservées.
