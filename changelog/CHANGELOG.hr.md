# Popis promjena

## 2.1.0

### Novo

- Dodatak je preveden na još 56 jezika kako bi ga ljudi u zemljama koje pokriva mogli koristiti na vlastitom jeziku: afrikaans, albanski, amharski, arapski, bangla, bugarski, burmanski, češki, danski, estonski, finski, francuski, grčki, gruzijski, hebrejski, hindski, hrvatski, irski, islandski, japanski, katalonski, kazaški, kineski (pojednostavljeno pismo), kineski (tradicionalno pismo, Hong Kong), kineski (tradicionalno pismo, Tajvan), kirgiski, korejski, latvijski, litavski, mađarski, makedonski, malajski, mongolski, nepalski, nizozemski, norveški bokmål, njemački, perzijski, poljski, portugalski (Brazil), portugalski (Portugal), rumunjski, ruski, slovački, slovenski, somalski, srpski, španjolski, švedski, tajlandski, talijanski, tamilski, turski, ukrajinski, urdski, vijetnamski. Indonezijski ostaje dostupan.
- Nazivi država u postavci Država, i u izvoru Google News svake države, prikazuju se na vašem jeziku i abecedno razvrstavaju prema njemu. Nazivi dolaze iz podataka Unicode CLDR u sustavu Windows.
- Popis država slijedi abecedna pravila jezika NVDA-a, uz redoslijed razvrstavanja ugrađen u Windows, pa su slova s dijakriticima i druga posebna slova ondje gdje ih očekujete.
- Dokumentacija dodatka prevedena je na svih 57 jezika.

### Za prevoditelje

- Nazivi država sada su dio predloška za prijevod (`locale-src/nvda.pot`), zajedno s nizovima sučelja.
- `tools/locales.py init` poznaje pravila množine svih gore navedenih jezika.

## 2.0.0

- Preimenovano iz Indonesian Newspapers u Izvori vijesti, s ugrađenim izvorima vijesti za svaku državu. Odaberite svoju državu u postavkama NVDA-a.
- Ako ste koristili Indonesian Newspapers, uklonite ga nakon instalacije Izvora vijesti jer oba koriste isti prečac. Vaši vlastiti izvori bit će preneseni.
