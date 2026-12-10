# Änderungsprotokoll

## 2.1.0

### Neu

- Die Erweiterung ist in 56 weitere Sprachen übersetzt, damit Menschen in den abgedeckten Ländern sie in ihrer eigenen Sprache nutzen können: Afrikaans, Albanisch, Amharisch, Arabisch, Bengalisch, Birmanisch, Bulgarisch, Chinesisch (Traditionell, Hongkong), Chinesisch (Traditionell, Taiwan), Chinesisch (Vereinfacht), Dänisch, Deutsch, Estnisch, Finnisch, Französisch, Georgisch, Griechisch, Hebräisch, Hindi, Irisch, Isländisch, Italienisch, Japanisch, Kasachisch, Katalanisch, Kirgisisch, Koreanisch, Kroatisch, Lettisch, Litauisch, Malaiisch, Mazedonisch, Mongolisch, Nepalesisch, Niederländisch, Norwegisch (Bokmål), Persisch, Polnisch, Portugiesisch (Brasilien), Portugiesisch (Portugal), Rumänisch, Russisch, Schwedisch, Serbisch, Slowakisch, Slowenisch, Somali, Spanisch, Tamil, Thailändisch, Tschechisch, Türkisch, Ukrainisch, Ungarisch, Urdu, Vietnamesisch. Indonesisch bleibt verfügbar.
- Ländernamen in der Einstellung Land und in der Google-News-Quelle jedes Landes werden in Ihrer Sprache angezeigt und darin alphabetisch sortiert. Die Namen stammen aus den Unicode-CLDR-Daten von Windows.
- Die Länderliste folgt den alphabetischen Regeln Ihrer NVDA-Sprache und nutzt dazu die in Windows integrierte Sortierreihenfolge, sodass Buchstaben mit Akzenten und andere Sonderbuchstaben dort stehen, wo Sie sie erwarten.
- Die Dokumentation der Erweiterung ist in alle 57 Sprachen übersetzt.

### Für Übersetzer

- Ländernamen sind jetzt Teil der Übersetzungsvorlage (`locale-src/nvda.pot`), zusammen mit den Texten der Oberfläche.
- `tools/locales.py init` kennt die Pluralregeln aller oben genannten Sprachen.

## 2.0.0

- Umbenannt von Indonesian Newspapers in Newsfeeds, mit integrierten Nachrichtenquellen für jedes Land. Wählen Sie Ihr Land in den NVDA-Einstellungen.
- Wenn Sie Indonesian Newspapers verwendet haben, entfernen Sie es nach der Installation von Newsfeeds, da beide dasselbe Tastenkürzel verwenden. Ihre eigenen Quellen werden übernommen.
