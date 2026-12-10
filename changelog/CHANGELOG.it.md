# Registro delle modifiche

## 2.1.0

### Novità

- Il componente aggiuntivo è tradotto in altre 56 lingue, così chi vive nei paesi che copre può usarlo nella propria lingua: afrikaans, albanese, amarico, arabo, bengalese, birmano, bulgaro, catalano, ceco, cinese (semplificato), cinese (tradizionale, Hong Kong), cinese (tradizionale, Taiwan), coreano, croato, danese, ebraico, estone, finlandese, francese, georgiano, giapponese, greco, hindi, irlandese, islandese, italiano, kazako, kirghiso, lettone, lituano, macedone, malese, mongolo, nepalese, norvegese bokmål, olandese, persiano, polacco, portoghese (Brasile), portoghese (Portogallo), rumeno, russo, serbo, slovacco, sloveno, somalo, spagnolo, svedese, tamil, tedesco, thailandese, turco, ucraino, ungherese, urdu, vietnamita. L'indonesiano resta disponibile.
- I nomi dei paesi nell'impostazione Paese, e nella fonte Google News di ogni paese, sono mostrati nella tua lingua e in ordine alfabetico secondo essa. Questi nomi provengono dai dati Unicode CLDR di Windows.
- L'elenco dei paesi segue le regole alfabetiche della lingua di NVDA, usando l'ordinamento integrato in Windows, così le lettere accentate e le altre lettere particolari si trovano dove te le aspetti.
- La documentazione del componente è tradotta in tutte le 57 lingue.

### Per i traduttori

- I nomi dei paesi fanno ora parte del modello di traduzione (`locale-src/nvda.pot`), insieme alle stringhe dell'interfaccia.
- `tools/locales.py init` conosce le regole del plurale di tutte le lingue sopra elencate.

## 2.0.0

- Rinominato da Indonesian Newspapers a Feed di notizie, con fonti di notizie integrate per ogni paese. Scegli il tuo paese nelle impostazioni di NVDA.
- Se usavi Indonesian Newspapers, rimuovilo dopo aver installato Feed di notizie, perché entrambi usano la stessa scorciatoia. Le tue fonti personalizzate vengono mantenute.
