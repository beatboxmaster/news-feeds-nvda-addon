# Seznam změn

## 2.1.0

### Novinky

- Doplněk je přeložen do dalších 56 jazyků, aby ho lidé v zemích, které pokrývá, mohli používat ve vlastním jazyce: afrikánština, albánština, amharština, arabština, barmština, bengálština, bulharština, čeština, čínština (tradiční, Hongkong), čínština (tradiční, Tchaj-wan), čínština (zjednodušené), dánština, estonština, finština, francouzština, gruzínština, hebrejština, hindština, chorvatština, irština, islandština, italština, japonština, katalánština, kazaština, korejština, kyrgyzština, litevština, lotyština, maďarština, makedonština, malajština, mongolština, němčina, nepálština, nizozemština, norština (bokmål), perština, polština, portugalština (Brazílie), portugalština (Portugalsko), rumunština, ruština, řečtina, slovenština, slovinština, somálština, srbština, španělština, švédština, tamilština, thajština, turečtina, ukrajinština, urdština, vietnamština. Indonéština zůstává k dispozici.
- Názvy zemí v nastavení Země a ve zdroji Google News každé země se zobrazují ve vašem jazyce a jsou podle něj řazeny abecedně. Názvy pocházejí z dat Unicode CLDR ve Windows.
- Seznam zemí se řídí abecedními pravidly jazyka NVDA s využitím řazení vestavěného ve Windows, takže písmena s diakritikou a další zvláštní písmena jsou tam, kde je očekáváte.
- Dokumentace doplňku je přeložena do všech 57 jazyků.

### Pro překladatele

- Názvy zemí jsou nyní součástí šablony překladu (`locale-src/nvda.pot`) spolu s řetězci rozhraní.
- `tools/locales.py init` zná pravidla množného čísla všech výše uvedených jazyků.

## 2.0.0

- Přejmenováno z Indonesian Newspapers na Zpravodajské kanály, s vestavěnými zpravodajskými zdroji pro každou zemi. Svou zemi zvolte v nastavení NVDA.
- Pokud jste používali Indonesian Newspapers, odeberte ho po instalaci Zpravodajských kanálů, protože oba používají stejnou zkratku. Vaše vlastní zdroje budou zachovány.
