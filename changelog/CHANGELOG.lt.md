# Pakeitimų žurnalas

## 2.1.0

### Nauja

- Priedas išverstas į dar 56 kalbas, kad jo apimamų šalių žmonės galėtų jį naudoti savo kalba: afrikanų, airių, albanų, amharų, arabų, bengalų, birmiečių, bulgarų, čekų, danų, estų, graikų, gruzinų, hebrajų, hindi, islandų, ispanų, italų, japonų, katalonų, kazachų, kinų (supaprastinti), kinų (tradiciniai, Honkongas), kinų (tradiciniai, Taivanas), kirgizų, korėjiečių, kroatų, latvių, lenkų, lietuvių, makedonų, malajiečių, mongolų, nepaliečių, norvegų bukmolas, olandų, persų, portugalų (Brazilija), portugalų (Portugalija), prancūzų, rumunų, rusų, serbų, slovakų, slovėnų, somaliečių, suomių, švedų, tajų, tamilų, turkų, ukrainiečių, urdų, vengrų, vietnamiečių, vokiečių. Indoneziečių kalba lieka prieinama.
- Šalių pavadinimai nustatyme Šalis ir kiekvienos šalies Google News šaltinyje rodomi jūsų kalba ir rikiuojami pagal jos abėcėlę. Pavadinimai paimti iš Windows Unicode CLDR duomenų.
- Šalių sąrašas laikosi jūsų NVDA kalbos abėcėlės taisyklių, naudodamas į Windows integruotą rikiavimo tvarką, todėl raidės su diakritiniais ženklais ir kitos ypatingos raidės yra ten, kur jų tikitės.
- Priedo dokumentacija išversta į visas 57 kalbas.

### Vertėjams

- Šalių pavadinimai dabar yra vertimo šablono (`locale-src/nvda.pot`) dalis kartu su sąsajos eilutėmis.
- `tools/locales.py init` žino visų aukščiau išvardytų kalbų daugiskaitos taisykles.

## 2.0.0

- Pervadinta iš Indonesian Newspapers į Naujienų srautus, su integruotais naujienų šaltiniais kiekvienai šaliai. Pasirinkite savo šalį NVDA nustatymuose.
- Jei naudojote Indonesian Newspapers, pašalinkite jį įdiegę Naujienų srautus, nes abu naudoja tą patį spartųjį klavišą. Jūsų šaltiniai perkeliami.
