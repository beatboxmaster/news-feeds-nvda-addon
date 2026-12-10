# Wijzigingslogboek

## 2.1.0

### Nieuw

- De add-on is vertaald in 56 extra talen, zodat mensen in de landen die hij dekt hem in hun eigen taal kunnen gebruiken: Afrikaans, Albanees, Amhaars, Arabisch, Bengaals, Birmaans, Bulgaars, Catalaans, Chinees (traditioneel, Hongkong), Chinees (traditioneel, Taiwan), Chinees (vereenvoudigd), Deens, Duits, Estisch, Fins, Frans, Georgisch, Grieks, Hebreeuws, Hindi, Hongaars, Iers, IJslands, Italiaans, Japans, Kazachs, Kirgizisch, Koreaans, Kroatisch, Lets, Litouws, Macedonisch, Maleis, Mongools, Nederlands, Nepalees, Noors - Bokmål, Oekraïens, Perzisch, Pools, Portugees (Brazilië), Portugees (Portugal), Roemeens, Russisch, Servisch, Sloveens, Slowaaks, Somalisch, Spaans, Tamil, Thai, Tsjechisch, Turks, Urdu, Vietnamees, Zweeds. Indonesisch blijft beschikbaar.
- Landnamen in de instelling Land, en in de Google News-bron van elk land, worden in uw taal getoond en daarin alfabetisch gesorteerd. De namen komen uit de Unicode CLDR-gegevens van Windows.
- De landenlijst volgt de alfabetische regels van uw NVDA-taal, met de sorteervolgorde die in Windows is ingebouwd, zodat letters met accenten en andere bijzondere letters staan waar u ze verwacht.
- De documentatie van de add-on is vertaald in alle 57 talen.

### Voor vertalers

- Landnamen maken nu deel uit van de vertaalsjabloon (`locale-src/nvda.pot`), naast de teksten van de interface.
- `tools/locales.py init` kent de meervoudsregels van alle bovenstaande talen.

## 2.0.0

- Hernoemd van Indonesian Newspapers naar Nieuwsfeeds, met ingebouwde nieuwsbronnen voor elk land. Kies uw land in de instellingen van NVDA.
- Als u Indonesian Newspapers gebruikte, verwijder het dan na het installeren van Nieuwsfeeds, omdat beide dezelfde sneltoets gebruiken. Uw eigen bronnen worden overgenomen.
