# Dnevnik sprememb

## 2.1.0

### Novosti

- Dodatek je preveden v dodatnih 56 jezikov, da ga lahko ljudje v državah, ki jih pokriva, uporabljajo v svojem jeziku: afrikanščina, albanščina, amharščina, arabščina, bengalščina, bolgarščina, burmanščina, češčina, danščina, estonščina, finščina, francoščina, grščina, gruzijščina, hebrejščina, hindijščina, hrvaščina, irščina, islandščina, italijanščina, japonščina, katalonščina, kazaščina, kirgiščina, kitajščina (poenostavljena pisava), kitajščina (tradicionalna pisava, Hongkong), kitajščina (tradicionalna pisava, Tajvan), knjižna norveščina, korejščina, latvijščina, litovščina, madžarščina, makedonščina, malajščina, mongolščina, nemščina, nepalščina, nizozemščina, perzijščina, poljščina, portugalščina (Brazilija), portugalščina (Portugalska), romunščina, ruščina, slovaščina, slovenščina, somalščina, srbščina, španščina, švedščina, tajščina, tamilščina, turščina, ukrajinščina, urdujščina, vietnamščina. Indonezijščina ostaja na voljo.
- Imena držav v nastavitvi Država in v viru Google News vsake države so prikazana v vašem jeziku in razvrščena po abecedi tega jezika. Imena izvirajo iz podatkov Unicode CLDR v sistemu Windows.
- Seznam držav upošteva abecedna pravila jezika NVDA, z vrstnim redom razvrščanja, vgrajenim v Windows, zato so črke s strešicami in druge posebne črke tam, kjer jih pričakujete.
- Dokumentacija dodatka je prevedena v vseh 57 jezikov.

### Za prevajalce

- Imena držav so zdaj del predloge za prevod (`locale-src/nvda.pot`), skupaj z nizi vmesnika.
- `tools/locales.py init` pozna pravila množine vseh zgoraj naštetih jezikov.

## 2.0.0

- Preimenovano iz Indonesian Newspapers v Novičarske vire, z vgrajenimi viri novic za vsako državo. Svojo državo izberite v nastavitvah NVDA.
- Če ste uporabljali Indonesian Newspapers, ga po namestitvi Novičarskih virov odstranite, saj oba uporabljata isto bližnjico. Vaši lastni viri se ohranijo.
