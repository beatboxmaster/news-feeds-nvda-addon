# Ändringslogg

## 2.1.0

### Nytt

- Tillägget är översatt till 56 fler språk, så att människor i länderna det täcker kan använda det på sitt eget språk: afrikaans, albanska, amhariska, arabiska, bengali, bulgariska, burmesiska, danska, estniska, finska, franska, georgiska, grekiska, hebreiska, hindi, iriska, isländska, italienska, japanska, katalanska, kazakiska, kinesiska (förenklad), kinesiska (traditionell, Hongkong), kinesiska (traditionell, Taiwan), kirgiziska, koreanska, kroatiska, lettiska, litauiska, makedonska, malajiska, mongoliska, nederländska, nepalesiska, norskt bokmål, persiska, polska, portugisiska (Brasilien), portugisiska (Portugal), rumänska, ryska, serbiska, slovakiska, slovenska, somaliska, spanska, svenska, tamil, thailändska, tjeckiska, turkiska, tyska, ukrainska, ungerska, urdu, vietnamesiska. Indonesiska finns kvar.
- Landsnamn i inställningen Land, och i varje lands Google News-källa, visas på ditt språk och sorteras i bokstavsordning efter det. Namnen kommer från Unicode CLDR-data i Windows.
- Landslistan följer de alfabetiska reglerna för ditt NVDA-språk, med den sorteringsordning som är inbyggd i Windows, så att bokstäver med accenter och andra särskilda bokstäver hamnar där du väntar dig.
- Tilläggets dokumentation är översatt till alla 57 språk.

### För översättare

- Landsnamn ingår nu i översättningsmallen (`locale-src/nvda.pot`), tillsammans med gränssnittets strängar.
- `tools/locales.py init` känner till pluralreglerna för alla språk ovan.

## 2.0.0

- Bytte namn från Indonesian Newspapers till Nyhetsflöden, med inbyggda nyhetskällor för alla länder. Välj ditt land i NVDA:s inställningar.
- Om du använde Indonesian Newspapers, ta bort det efter att du installerat Nyhetsflöden, eftersom båda använder samma kortkommando. Dina egna källor förs över.
