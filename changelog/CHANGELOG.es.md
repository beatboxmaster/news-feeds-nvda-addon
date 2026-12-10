# Registro de cambios

## 2.1.0

### Novedades

- El complemento está traducido a 56 idiomas más, para que las personas de los países que cubre puedan usarlo en su propio idioma: afrikáans, albanés, alemán, amárico, árabe, bengalí, birmano, búlgaro, catalán, checo, chino (simplificado), chino (tradicional, RAE de Hong Kong [China]), chino (tradicional, Taiwán), coreano, croata, danés, eslovaco, esloveno, español, estonio, finés, francés, georgiano, griego, hebreo, hindi, húngaro, irlandés, islandés, italiano, japonés, kazajo, kirguís, letón, lituano, macedonio, malayo, mongol, neerlandés, nepalí, noruego bokmal, persa, polaco, portugués (Brasil), portugués (Portugal), rumano, ruso, serbio, somalí, sueco, tailandés, tamil, turco, ucraniano, urdu, vietnamita. El indonesio sigue disponible.
- Los nombres de los países en la opción País, y en la fuente Google News de cada país, se muestran en su idioma y en orden alfabético según él. Estos nombres provienen de los datos Unicode CLDR de Windows.
- La lista de países sigue las reglas alfabéticas del idioma de NVDA, con el orden de clasificación integrado en Windows, de modo que las letras con tilde y otras letras especiales aparecen donde usted las espera.
- La documentación del complemento está traducida a los 57 idiomas.

### Para traductores

- Los nombres de los países forman ahora parte de la plantilla de traducción (`locale-src/nvda.pot`), junto con las cadenas de la interfaz.
- `tools/locales.py init` conoce las reglas de plural de todos los idiomas anteriores.

## 2.0.0

- Cambió de nombre de Indonesian Newspapers a Fuentes de noticias, con fuentes de noticias integradas para cada país. Elija su país en las opciones de NVDA.
- Si usaba Indonesian Newspapers, elimínelo después de instalar Fuentes de noticias, ya que ambos usan el mismo atajo. Sus fuentes personalizadas se conservan.
