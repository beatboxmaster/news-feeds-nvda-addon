# Változásnapló

## 2.1.0

### Újdonságok

- A bővítmény további 56 nyelvre lett lefordítva, hogy az általa lefedett országok lakói saját nyelvükön használhassák: afrikaans, albán, amhara, arab, bangla, bolgár, burmai, cseh, dán, észt, finn, francia, görög, grúz, héber, hindi, holland, horvát, ír, izlandi, japán, katalán, kazah, kínai (Egyszerűsített), kínai (Hagyományos, Hongkong), kínai (Hagyományos, Tajvan), kirgiz, koreai, lengyel, lett, litván, macedón, magyar, maláj, mongol, német, nepáli, norvég (bokmål), olasz, orosz, perzsa, portugál (Brazília), portugál (Portugália), román, spanyol, svéd, szerb, szlovák, szlovén, szomáli, tamil, thai, török, ukrán, urdu, vietnámi. Az indonéz továbbra is elérhető.
- Az Ország beállításban és az egyes országok Google News forrásában az országnevek az Ön nyelvén jelennek meg, és aszerint ábécérendben. A nevek a Windows Unicode CLDR adataiból származnak.
- Az országlista az NVDA nyelvének ábécérendjét követi a Windowsba épített rendezési sorrend segítségével, így az ékezetes és más különleges betűk ott vannak, ahol várja őket.
- A bővítmény dokumentációja mind az 57 nyelvre le lett fordítva.

### Fordítóknak

- Az országnevek mostantól a fordítási sablon (`locale-src/nvda.pot`) részei, a felület szövegei mellett.
- A `tools/locales.py init` ismeri a fenti nyelvek mindegyikének többesszám-szabályait.

## 2.0.0

- Átnevezve Indonesian Newspapers-ről Hírcsatornákra, minden országhoz beépített hírforrásokkal. Válassza ki országát az NVDA beállításaiban.
- Ha az Indonesian Newspapers bővítményt használta, távolítsa el a Hírcsatornák telepítése után, mert mindkettő ugyanazt a billentyűparancsot használja. A saját forrásai megmaradnak.
