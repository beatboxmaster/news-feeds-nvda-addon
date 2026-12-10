# Veranderingslog

## 2.1.0

### Nuut

- Die byvoeging is in 56 nuwe tale vertaal, sodat mense in die lande wat dit dek dit in hul eie taal kan gebruik: Afrikaans, Albanees, Amharies, Arabies, Bengaals, Birmaans, Boeknoors, Bulgaars, Chinees (Tradisioneel, Hongkong), Chinees (Tradisioneel, Taiwan), Chinees (Vereenvoudig), Deens, Duits, Estnies, Fins, Frans, Georgies, Grieks, Hebreeus, Hindi, Hongaars, Iers, Italiaans, Japannees, Katalaans, Kazaks, Kirgisies, Koreaans, Kroaties, Letties, Litaus, Maleis, Masedonies, Mongools, Nederlands, Nepalees, Oekraïens, Oerdoe, Persies, Pools, Portugees (Brasilië), Portugees (Portugal), Roemeens, Russies, Serwies, Slowaaks, Sloweens, Somalies, Spaans, Sweeds, Tamil, Thai, Tsjeggies, Turks, Viëtnamees, Yslands. Indonesies bly beskikbaar.
- Landname in die Land-instelling, en in elke land se Google News-bron, word in jou taal gewys en alfabeties daarvolgens gesorteer. Die name kom uit die Unicode CLDR-data in Windows.
- Die Land-lys volg die alfabetiese reëls van jou NVDA-taal, met die sorteervolgorde wat in Windows ingebou is, sodat letters met aksente en ander spesiale letters staan waar jy hulle verwag.
- Die byvoeging se dokumentasie is in al 57 tale vertaal.

### Vir vertalers

- Landname is nou deel van die vertaalsjabloon (`locale-src/nvda.pot`), saam met die koppelvlak se stringe.
- `tools/locales.py init` ken die meervoudreëls van al die tale hierbo.

## 2.0.0

- Hernoem van Indonesian Newspapers na Nuusvoere, met ingeboude nuusbronne vir elke land. Kies jou land in die NVDA-instellings.
- As jy Indonesian Newspapers gebruik het, verwyder dit nadat jy Nuusvoere geïnstalleer het, want albei gebruik dieselfde kortpad. Jou eie bronne word oorgedra.
