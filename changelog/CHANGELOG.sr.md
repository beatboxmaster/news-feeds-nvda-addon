# Spisak promena

## 2.1.0

### Novo

- Dodatak je preveden na još 56 jezika kako bi ljudi u zemljama koje pokriva mogli da ga koriste na svom jeziku: afrikans, albanski, amharski, arapski, bengalski, bugarski, burmanski, češki, danski, estonski, finski, francuski, grčki, gruzijski, hebrejski, hindi, holandski, hrvatski, irski, islandski, italijanski, japanski, katalonski, kazaški, kineski (pojednostavljeno kinesko pismo), kineski (tradicionalno kinesko pismo, SAR Hongkong [Kina]), kineski (tradicionalno kinesko pismo, Tajvan), kirgiski, korejski, letonski, litvanski, mađarski, makedonski, malajski, mongolski, nemački, nepalski, norveški bukmol, persijski, poljski, portugalski (Brazil), portugalski (Portugalija), rumunski, ruski, slovački, slovenački, somalski, srpski, španski, švedski, tajski, tamilski, turski, ukrajinski, urdu, vijetnamski. Indonežanski ostaje dostupan.
- Nazivi država u podešavanju Država, i u izvoru Google News svake države, prikazuju se na vašem jeziku i abecedno ređaju prema njemu. Nazivi potiču iz podataka Unicode CLDR u sistemu Windows.
- Spisak država prati abecedna pravila jezika NVDA, uz redosled sortiranja ugrađen u Windows, pa su slova sa dijakriticima i druga posebna slova tamo gde ih očekujete.
- Dokumentacija dodatka prevedena je na svih 57 jezika.

### Za prevodioce

- Nazivi država sada su deo šablona za prevod (`locale-src/nvda.pot`), zajedno sa niskama interfejsa.
- `tools/locales.py init` poznaje pravila množine svih gore navedenih jezika.

## 2.0.0

- Preimenovano iz Indonesian Newspapers u Izvori vesti, sa ugrađenim izvorima vesti za svaku državu. Izaberite svoju državu u podešavanjima NVDA.
- Ako ste koristili Indonesian Newspapers, uklonite ga posle instalacije Izvora vesti, jer oba koriste istu prečicu. Vaši sopstveni izvori biće preneti.
