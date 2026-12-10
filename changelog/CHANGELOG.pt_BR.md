# Registro de alterações

## 2.1.0

### Novidades

- O complemento está traduzido para mais 56 idiomas, para que as pessoas dos países que ele cobre possam usá-lo no próprio idioma: africâner, albanês, alemão, amárico, árabe, bengali, birmanês, bokmål norueguês, búlgaro, catalão, cazaque, chinês (simplificado), chinês (tradicional, Hong Kong), chinês (tradicional, Taiwan), coreano, croata, dinamarquês, eslovaco, esloveno, espanhol, estoniano, finlandês, francês, georgiano, grego, hebraico, híndi, holandês, húngaro, irlandês, islandês, italiano, japonês, letão, lituano, macedônio, malaio, mongol, nepalês, persa, polonês, português (Brasil), português (Portugal), quirguiz, romeno, russo, sérvio, somali, sueco, tailandês, tâmil, tcheco, turco, ucraniano, urdu, vietnamita. O indonésio continua disponível.
- Os nomes dos países na configuração País, e na fonte Google News de cada país, são exibidos no seu idioma e em ordem alfabética nele. Esses nomes vêm dos dados Unicode CLDR do Windows.
- A lista de países segue as regras alfabéticas do idioma do NVDA, usando a ordem de classificação embutida no Windows, para que letras acentuadas e outras letras especiais fiquem onde você espera.
- A documentação do complemento está traduzida para os 57 idiomas.

### Para tradutores

- Os nomes dos países agora fazem parte do modelo de tradução (`locale-src/nvda.pot`), junto com as strings da interface.
- `tools/locales.py init` conhece as regras de plural de todos os idiomas acima.

## 2.0.0

- Renomeado de Indonesian Newspapers para Feeds de notícias, com fontes de notícias embutidas para cada país. Escolha seu país nas configurações do NVDA.
- Se você usava o Indonesian Newspapers, remova-o depois de instalar o Feeds de notícias, pois os dois usam o mesmo atalho. Suas fontes personalizadas são mantidas.
