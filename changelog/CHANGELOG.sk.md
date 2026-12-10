# Zoznam zmien

## 2.1.0

### Novinky

- Doplnok je preložený do ďalších 56 jazykov, aby ho ľudia v krajinách, ktoré pokrýva, mohli používať vo vlastnom jazyku: afrikánčina, albánčina, amharčina, arabčina, barmčina, bengálčina, bulharčina, čeština, čínština (tradičné, Hongkong), čínština (tradičné, Taiwan), čínština (zjednodušené), dánčina, estónčina, fínčina, francúzština, gréčtina, gruzínčina, hebrejčina, hindčina, holandčina, chorvátčina, írčina, islandčina, japončina, katalánčina, kazaština, kirgizština, kórejčina, litovčina, lotyština, macedónčina, maďarčina, malajčina, mongolčina, nemčina, nepálčina, nórčina (bokmal), perzština, poľština, portugalčina (Brazília), portugalčina (Portugalsko), rumunčina, ruština, slovenčina, slovinčina, somálčina, srbčina, španielčina, švédčina, taliančina, tamilčina, thajčina, turečtina, ukrajinčina, urdčina, vietnamčina. Indonézština zostáva k dispozícii.
- Názvy krajín v nastavení Krajina a v zdroji Google News každej krajiny sa zobrazujú vo vašom jazyku a sú podľa neho zoradené abecedne. Názvy pochádzajú z údajov Unicode CLDR vo Windows.
- Zoznam krajín sa riadi abecednými pravidlami jazyka NVDA s využitím radenia vstavaného vo Windows, takže písmená s diakritikou a ďalšie zvláštne písmená sú tam, kde ich očakávate.
- Dokumentácia doplnku je preložená do všetkých 57 jazykov.

### Pre prekladateľov

- Názvy krajín sú teraz súčasťou šablóny prekladu (`locale-src/nvda.pot`) spolu s reťazcami rozhrania.
- `tools/locales.py init` pozná pravidlá množného čísla všetkých vyššie uvedených jazykov.

## 2.0.0

- Premenované z Indonesian Newspapers na Spravodajské kanály, so vstavanými spravodajskými zdrojmi pre každú krajinu. Svoju krajinu vyberte v nastaveniach NVDA.
- Ak ste používali Indonesian Newspapers, po inštalácii Spravodajských kanálov ho odstráňte, pretože oba používajú rovnakú skratku. Vaše vlastné zdroje sa zachovajú.
