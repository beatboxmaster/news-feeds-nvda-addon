# Jurnal de modificări

## 2.1.0

### Noutăți

- Suplimentul este tradus în încă 56 de limbi, astfel încât oamenii din țările pe care le acoperă să îl poată folosi în propria limbă: afrikaans, albaneză, amharică, arabă, bengaleză, birmană, bulgară, catalană, cehă, chineză (simplificată), chineză (tradițională, Hong Kong), chineză (tradițională, Taiwan), coreeană, croată, daneză, ebraică, estonă, finlandeză, franceză, georgiană, germană, greacă, hindi, irlandeză, islandeză, italiană, japoneză, kazahă, kârgâză, letonă, lituaniană, macedoneană, maghiară, malaeză, mongolă, neerlandeză, nepaleză, norvegiană bokmål, persană, poloneză, portugheză (Brazilia), portugheză (Portugalia), română, rusă, sârbă, slovacă, slovenă, somaleză, spaniolă, suedeză, tamilă, thailandeză, turcă, ucraineană, urdu, vietnameză. Indoneziana rămâne disponibilă.
- Numele țărilor din setarea Țară, și din sursa Google News a fiecărei țări, sunt afișate în limba dumneavoastră și sortate alfabetic în aceasta. Numele provin din datele Unicode CLDR din Windows.
- Lista țărilor respectă regulile alfabetice ale limbii NVDA, folosind ordinea de sortare integrată în Windows, astfel încât literele cu diacritice și alte litere speciale se află acolo unde vă așteptați.
- Documentația suplimentului este tradusă în toate cele 57 de limbi.

### Pentru traducători

- Numele țărilor fac acum parte din șablonul de traducere (`locale-src/nvda.pot`), alături de șirurile interfeței.
- `tools/locales.py init` cunoaște regulile de plural ale tuturor limbilor de mai sus.

## 2.0.0

- Redenumit din Indonesian Newspapers în Fluxuri de știri, cu surse de știri integrate pentru fiecare țară. Alegeți țara în setările NVDA.
- Dacă ați folosit Indonesian Newspapers, eliminați-l după instalarea Fluxuri de știri, deoarece ambele folosesc aceeași scurtătură. Sursele personalizate sunt păstrate.
