# Muutosloki

## 2.1.0

### Uutta

- Lisäosa on käännetty 56 uudelle kielelle, jotta sen kattamien maiden ihmiset voivat käyttää sitä omalla kielellään: afrikaans, albania, amhara, arabia, bengali, bulgaria, burma, espanja, georgia, heprea, hindi, hollanti, iiri, islanti, italia, japani, katalaani, kazakki, kiina (perinteinen, Hongkong), kiina (perinteinen, Taiwan), kiina (yksinkertaistettu), kirgiisi, korea, kreikka, kroatia, latvia, liettua, makedonia, malaiji, mongoli, nepali, norjan bokmål, persia, portugali (Brasilia), portugali (Portugali), puola, ranska, romania, ruotsi, saksa, serbia, slovakki, sloveeni, somali, suomi, tamili, tanska, thai, tšekki, turkki, ukraina, unkari, urdu, venäjä, vietnam, viro. Indonesia on yhä saatavilla.
- Maiden nimet Maa-asetuksessa ja kunkin maan Google News -lähteessä näytetään omalla kielelläsi ja aakkostetaan sen mukaan. Nimet tulevat Windowsin Unicode CLDR -tiedoista.
- Maaluettelo noudattaa NVDA:n kielen aakkosjärjestyssääntöjä Windowsiin sisäänrakennetun lajittelujärjestyksen avulla, joten aksentilliset ja muut erikoiskirjaimet ovat siellä, missä niitä odotat.
- Lisäosan ohjeet on käännetty kaikille 57 kielelle.

### Kääntäjille

- Maiden nimet ovat nyt osa käännöspohjaa (`locale-src/nvda.pot`) käyttöliittymän merkkijonojen rinnalla.
- `tools/locales.py init` tuntee kaikkien yllä mainittujen kielten monikkosäännöt.

## 2.0.0

- Nimi muutettu Indonesian Newspapers -nimestä Uutissyötteiksi, ja jokaiselle maalle on sisäänrakennetut uutislähteet. Valitse maasi NVDA:n asetuksista.
- Jos käytit Indonesian Newspapers -lisäosaa, poista se asennettuasi Uutissyötteet, koska molemmat käyttävät samaa pikanäppäintä. Omat lähteesi siirtyvät mukana.
