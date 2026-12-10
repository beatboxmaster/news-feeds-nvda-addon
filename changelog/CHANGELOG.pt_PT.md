# Registo de alterações

## 2.1.0

### Novidades

- O extra está traduzido em mais 56 idiomas, para que as pessoas dos países que abrange o possam usar no seu próprio idioma: africanês, albanês, alemão, amárico, árabe, bengalês, birmanês, búlgaro, catalão, cazaque, checo, chinês (simplificado), chinês (tradicional, Hong Kong), chinês (tradicional, Taiwan), coreano, croata, dinamarquês, eslovaco, esloveno, espanhol, estónio, finlandês, francês, georgiano, grego, hebraico, hindi, húngaro, irlandês, islandês, italiano, japonês, letão, lituano, macedónio, malaio, mongol, neerlandês, nepalês, norueguês bokmål, persa, polaco, português (Brasil), português (Portugal), quirguiz, romeno, russo, sérvio, somali, sueco, tailandês, tâmil, turco, ucraniano, urdu, vietnamita. O indonésio continua disponível.
- Os nomes dos países na definição País, e na fonte Google News de cada país, são mostrados no seu idioma e por ordem alfabética nesse idioma. Estes nomes vêm dos dados Unicode CLDR do Windows.
- A lista de países segue as regras alfabéticas do idioma do NVDA, usando a ordem de ordenação incorporada no Windows, para que as letras acentuadas e outras letras especiais fiquem onde as espera.
- A documentação do extra está traduzida nos 57 idiomas.

### Para tradutores

- Os nomes dos países fazem agora parte do modelo de tradução (`locale-src/nvda.pot`), juntamente com as cadeias da interface.
- `tools/locales.py init` conhece as regras de plural de todos os idiomas acima.

## 2.0.0

- Mudou de nome de Indonesian Newspapers para Feeds de notícias, com fontes noticiosas incorporadas para cada país. Escolha o seu país nas definições do NVDA.
- Se utilizava o Indonesian Newspapers, remova-o depois de instalar o Feeds de notícias, pois ambos usam o mesmo atalho. As suas fontes personalizadas são mantidas.
