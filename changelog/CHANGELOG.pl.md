# Dziennik zmian

## 2.1.0

### Nowości

- Dodatek jest przetłumaczony na 56 kolejnych języków, aby mieszkańcy obsługiwanych krajów mogli z niego korzystać we własnym języku: afrikaans, albański, amharski, arabski, bengalski, birmański, bułgarski, chiński (tradycyjne, SRA Hongkong [Chiny]), chiński (tradycyjne, Tajwan), chiński (uproszczone), chorwacki, czeski, duński, estoński, fiński, francuski, grecki, gruziński, hebrajski, hindi, hiszpański, irlandzki, islandzki, japoński, kataloński, kazachski, kirgiski, koreański, litewski, łotewski, macedoński, malajski, mongolski, nepalski, niderlandzki, niemiecki, norweski (bokmål), perski, polski, portugalski (Brazylia), portugalski (Portugalia), rosyjski, rumuński, serbski, słowacki, słoweński, somalijski, szwedzki, tajski, tamilski, turecki, ukraiński, urdu, węgierski, wietnamski, włoski. Indonezyjski pozostaje dostępny.
- Nazwy krajów w ustawieniu Kraj oraz w źródle Google News każdego kraju są wyświetlane w Twoim języku i sortowane alfabetycznie według niego. Nazwy pochodzą z danych Unicode CLDR w systemie Windows.
- Lista krajów jest sortowana według reguł alfabetu języka NVDA, z użyciem kolejności sortowania wbudowanej w system Windows, dzięki czemu litery ze znakami diakrytycznymi i inne litery specjalne są tam, gdzie się ich spodziewasz.
- Dokumentacja dodatku jest przetłumaczona na wszystkie 57 języków.

### Dla tłumaczy

- Nazwy krajów są teraz częścią szablonu tłumaczenia (`locale-src/nvda.pot`), obok tekstów interfejsu.
- `tools/locales.py init` zna reguły liczby mnogiej wszystkich powyższych języków.

## 2.0.0

- Zmiana nazwy z Indonesian Newspapers na Kanały wiadomości, z wbudowanymi źródłami wiadomości dla każdego kraju. Wybierz kraj w ustawieniach NVDA.
- Jeśli używałeś Indonesian Newspapers, usuń go po zainstalowaniu Kanałów wiadomości, ponieważ oba używają tego samego skrótu. Twoje własne źródła zostaną przeniesione.
