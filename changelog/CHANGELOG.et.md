# Muudatuste logi

## 2.1.0

### Uut

- Lisandmoodul on tõlgitud veel 56 keelde, et selle hõlmatud riikide inimesed saaksid seda oma keeles kasutada: afrikaani, albaania, amhara, araabia, bengali, birma, bulgaaria, eesti, gruusia, heebrea, hiina (lihtsustatud), hiina (traditsiooniline, Hongkong), hiina (traditsiooniline, Taiwan), hindi, hispaania, hollandi, horvaadi, iiri, islandi, itaalia, jaapani, kasahhi, katalaani, kirgiisi, korea, kreeka, leedu, läti, makedoonia, malai, mongoli, nepali, norra bokmål, poola, portugali (Brasiilia), portugali (Portugal), prantsuse, pärsia, rootsi, rumeenia, saksa, serbia, slovaki, sloveeni, somaali, soome, taani, tai, tamili, tšehhi, türgi, ukraina, ungari, urdu, vene, vietnami. Indoneesia keel on endiselt saadaval.
- Riikide nimed sättes Riik ja iga riigi Google Newsi allikas kuvatakse teie keeles ja sorteeritakse selle järgi tähestikuliselt. Nimed pärinevad Windowsi Unicode CLDR andmetest.
- Riikide loend järgib teie NVDA keele tähestikureegleid, kasutades Windowsi sisseehitatud sortimisjärjestust, nii et täpitähed ja muud erimärgid on seal, kus neid ootate.
- Lisandmooduli dokumentatsioon on tõlgitud kõigisse 57 keelde.

### Tõlkijatele

- Riikide nimed on nüüd osa tõlkemallist (`locale-src/nvda.pot`) koos liidese stringidega.
- `tools/locales.py init` tunneb kõigi ülaltoodud keelte mitmuse reegleid.

## 2.0.0

- Nimetati Indonesian Newspapersist ümber Uudistevoogudeks, sisseehitatud uudisteallikatega igale riigile. Valige oma riik NVDA sätetes.
- Kui kasutasite Indonesian Newspapersit, eemaldage see pärast Uudistevoogude paigaldamist, sest mõlemad kasutavad sama kiirklahvi. Teie oma allikad viiakse üle.
