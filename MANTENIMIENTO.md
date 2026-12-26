# Mantenimiento de Handlens

Notas para quien edita el sitio. La presentación para el público está en
[`README.md`](README.md).

Handlens es la colección de herramientas de Francisco Javier Álvarez-Martínez,
Investigador Principal y Daniel Carasso Fellow en el IDiBE de la Universidad Miguel
Hernández. Se publica con GitHub Pages en <https://f-j-a-m.github.io>.

## Qué hay aquí

Cada página es un único archivo con todo dentro:

- `es/index.html` e `index.html`, la portada de Handlens en español y en inglés. La
  inglesa es la de la raíz, <https://f-j-a-m.github.io/>, y la española está en
  <https://f-j-a-m.github.io/es/>.
- `es/about/index.html` y `about/index.html`, la página del autor, en los dos idiomas:
  cargo, cifras, proyecto actual, líneas de investigación y currículum.
- `cv/index.html` y `en/cv/index.html`, el currículum en español y en inglés. Conservan
  la dirección de siempre porque hay enlaces y una tarea programada que la usan.
- `en/index.html` solo redirige: era la portada en inglés, y hay enlaces antiguos a ella.
- `ricecycle/index.html`, la página del proyecto RiceCycle, solo en inglés, servida en
  <https://f-j-a-m.github.io/ricecycle/>.
- `navidad/index.html`, la felicitación de Navidad, servida en
  <https://f-j-a-m.github.io/navidad/>. No está enlazada desde ninguna otra página.
- `aireviewer/index.html`, la herramienta AIReviewer, servida en
  <https://f-j-a-m.github.io/aireviewer/>. La acompaña `cistus-ejemplo.csv`, con
  los datos del botón de ejemplo.
- `optimizador-extraccion/index.html`, el Optimizador de extracciones, servido en
  <https://f-j-a-m.github.io/optimizador-extraccion/>. Lo acompaña
  `pera-ejemplo.csv`, con los datos de su ejemplo.
- `antibacterianos/index.html`, la base de datos de actividad antibacteriana,
  servida en <https://f-j-a-m.github.io/antibacterianos/>. La acompañan
  `actividad-antibacteriana.csv` y `productos-naturales.csv`, las dos tablas
  completas como archivo fijo para enlazarlas o leerlas desde un programa. Los
  datos van también dentro del HTML, así que la página funciona sin ellos.
- `ssbd-lca/index.html`, SSbD and LCA Workbench, la evaluación de seguridad y
  sostenibilidad desde el diseño con análisis de ciclo de vida, solo en inglés, servida
  en <https://f-j-a-m.github.io/ssbd-lca/>. El ejemplo de la paja de arroz va dentro.
- `aireviewer/en/index.html`, `optimizador-extraccion/en/index.html` y
  `antibacterianos/en/index.html`, las versiones en inglés de las tres
  herramientas de este repositorio, generadas desde las españolas (ver «Versión
  en inglés»). La última lleva al lado sus dos CSV con las columnas en inglés.

No hay dependencias, ni instalación, ni paso de compilación: editar el archivo y
guardarlo es todo lo que hace falta para cambiar la página.

La portada ordena las herramientas por el momento del estudio en que se usan: saber qué
hay publicado, planificar, leer los resultados y valorar el proceso completo.
AIReviewer, el Optimizador de extracciones, la base de datos antibacteriana y SSbD and
LCA Workbench están en este
repositorio; las demás viven en los suyos y se sirven como subcarpetas de este
dominio:

| Herramienta | Repositorio | Dirección | En inglés |
|---|---|---|---|
| Analizador de placas MIC | [`analizador-mic`](https://github.com/F-J-A-M/analizador-mic) | <https://f-j-a-m.github.io/analizador-mic/> | `en/` del suyo |
| Calculadora de síntesis de CuONPs | [`calculadora-cuonps`](https://github.com/F-J-A-M/calculadora-cuonps) | <https://f-j-a-m.github.io/calculadora-cuonps/> | `en/` del suyo |
| Optimizador de extracciones | este, en `optimizador-extraccion/` | <https://f-j-a-m.github.io/optimizador-extraccion/> | `optimizador-extraccion/en/` |
| AIReviewer | este, en `aireviewer/` | <https://f-j-a-m.github.io/aireviewer/> | `aireviewer/en/` |
| Actividad antibacteriana de productos naturales | este, en `antibacterianos/` | <https://f-j-a-m.github.io/antibacterianos/> | `antibacterianos/en/` |
| SSbD and LCA Workbench | este, en `ssbd-lca/` | solo en inglés | <https://f-j-a-m.github.io/ssbd-lca/> |

## La marca

- **Nombre.** Handlens, en una palabra y con mayúscula inicial, también en español. Es la
  lupa de mano que se lleva en el bolsillo.
- **Símbolo.** Una lupa de bolsillo abierta: el aro con un punto rojo y la funda, que es
  una gota. Va dentro del HTML, en `<a class="logo">`, y en el icono de la pestaña.
- **Color.** Blanco, negro `#111114` y rojo `#e3122f`, con grises neutros. El rojo marca
  solo lo importante: la funda y el punto de la lupa, y lo que hay que mirar en una
  figura. En los textos se usa `#d8102f`, y en oscuro `#ff5868`, para que se lean bien.
  Las variables están al principio del `<style>` de la portada y de la página del autor.
  En la portada, cada herramienta conserva sus colores en su tarjeta: clases `f1` a `f5`,
  con el fondo en `--field` y el resaltado en `--hot`.
- **Letra.** Archivo, ancha y muy negra en los títulos.
- **La lupa de la portada** dibuja las mismas figuras de las tarjetas y las amplía. No hay
  que tocarla al cambiar una figura. Al añadir una herramienta sí: hace falta una
  posición más en `P`, dentro del último `<script>`.
- **Imagen para compartir.** `img/tarjeta-handlens.png` y `-en` son la portada a
  1200 × 630, abierta con `?foto` (lupa quieta) y sin menú, texto ni botones.

## Versión en inglés

El currículum está en español y en inglés, en archivos separados que se escriben a mano.
**Cualquier cambio en uno hay que hacerlo también en el otro.** Las publicaciones
son iguales en los dos, salvo los textos de ayuda de `D1` y `Q1`.

La portada, la página del autor y las herramientas son distintas: su versión en inglés
no se escribe a mano, sino que la **genera un programa** a partir de la española, para
que el código sea exactamente el mismo en los dos idiomas.

- Los textos que ya van en los dos idiomas, `L('español','inglés')`, no se tocan:
  son los de las figuras y el artículo, que cada persona saca en el idioma que
  elija.
- `traduccion/<nombre>.txt` es la tabla de traducción de una página: dice de qué
  archivo sale, a cuál va y, línea a línea, qué texto español (`-`) se cambia por
  qué texto inglés (`+`). Con `~` se marca lo que debe quedarse en español
  (nombres propios, listas de palabras en varios idiomas, nombres de variables).
- `python3 traduccion/generar.py` rehace todas las páginas en inglés;
  `--revisar` solo comprueba que están al día y falla si no lo están.
- `python3 traduccion/tablas_csv.py` rehace los dos CSV de `antibacterianos/` en los dos
  idiomas a partir de los datos de cada página; `--revisar` los comprueba.

**Después de tocar una página en español hay que volver a generar la inglesa.**
Si un texto de la tabla ya no está en la página, el programa se para y dice
cuál: entonces hay que actualizar la tabla, nunca el archivo generado. Al
terminar avisa de lo que parezca haberse quedado en español.

Las páginas en inglés se sirven en la subcarpeta `en/` de cada herramienta
(<https://f-j-a-m.github.io/aireviewer/en/>, etc.), enlazadas desde la española
con `hreflang` y un enlace «English» en la cabecera.

## Buscadores y enlaces compartidos

- `sitemap.xml` lista todas las páginas, incluidas las herramientas de otros
  repositorios. Al añadir una página o una herramienta, hay que añadirla ahí.
- La cabecera de cada página lleva su descripción, la imagen que aparece al
  compartir el enlace (en `img/`, de 1200 × 630; las que acaban en `-en` son las de
  las páginas en inglés) y datos estructurados de
  schema.org. Si cambian el cargo o los perfiles, hay que actualizarlos también en
  el bloque `application/ld+json` de las páginas del autor y los currículums.
- Los datos estructurados de los artículos los genera cada currículum a partir de
  su propia lista: no hay que tocarlos.

## RiceCycle

`ricecycle/index.html` presenta el proyecto a posibles colaboradores y al público.
Está solo en inglés y se escribe a mano: no pasa por `traduccion/`.

**No debe contener resultados sin publicar.** Todo lo que cuenta es público
(título, financiación, prensa) o conocimiento general, y las cifras de contexto
llevan su fuente al final de la página. Los dibujos son conceptuales y lo dicen.

- Los colores significan siempre lo mismo: azul, agua; verde, cultivo; dorado,
  paja; rojo, compuestos bioactivos.
- Las etapas del ciclo son los bloques `<div class="pan">`. `data-w` y `data-n`
  son su posición en el dibujo ancho y en el de móvil.
- Los textos de cada mes están en `MES`; los de cada tipo de colaborador, en `ROL`.
- `EMAIL` está vacío a propósito. Si se rellena, aparece un botón «Send by email»
  junto al de LinkedIn.
- Al imprimir sale solo la hoja resumen en A4 (`<section class="sheet">`), no la
  página. Si cambia un dato, hay que cambiarlo también ahí.
- El código QR apunta a <https://f-j-a-m.github.io/ricecycle/>. Si cambia la
  dirección, hay que volver a generarlo en los dos sitios donde aparece.
- No lleva logotipos de la Fundación ni de la Comunidad SABE, solo su nombre.

## Felicitación de Navidad

`navidad/index.html` es una felicitación interactiva: un copo de nieve que, al bajar
la cámara, resulta ser un árbol. Es la misma figura en 3D: los pisos del árbol
ramifican todos en los mismos radios y, vistos desde arriba, se superponen en un
copo. Está escrita en WebGL 2, sin librerías.

- **Dedicarla.** El nombre va en la dirección, detrás de `#`, con guiones bajos por
  espacios: <https://f-j-a-m.github.io/navidad/#Ana_y_Luis>. De cada nombre sale
  siempre el mismo copo. Lo que va detrás de `#` no se envía al servidor.
- **Cambiar los textos.** Las tres frases del principio están en `<div id="voz">` y
  el deseo final, en `<div id="deseo">`. Para otro año basta con cambiar «2027» ahí.
- **La figura** se construye en `cultiva()`; el guion y los tiempos, en `cuadro()`.
- **La música** es «Noche de paz» (F. X. Gruber, 1818), de dominio público, y la
  genera el navegador. Solo suena si se pulsa «Música».
- Con «reducir movimiento» activado aparece directamente el árbol, quieto. Sin
  WebGL 2 se ve la imagen `img/tarjeta-navidad.jpg`, la misma que sale al compartir.
- Para rehacer esa imagen, abrir `navidad/?foto` a 1200 × 630 y ejecutar en la
  consola `document.body.className='foto';foto({})`.

## AIReviewer

Versión web del cuaderno de Python del artículo
[Artificial Intelligence Applied to Improve Scientific Reviews](https://doi.org/10.3390/antibiotics12020327).
Lee exportaciones de Scopus, Web of Science y PubMed (CSV, Excel, RIS, BibTeX o
texto), agrupa los artículos por temas y exporta las figuras y una tabla en Excel.
Todo se calcula en el navegador.

Los autores originales del cuaderno son Fernando Borrás-Rocher, Enrique
Barrajón-Catalán y Vicente Micol, que figuran también como autores del programa.

El archivo tiene tres bloques de código:

- `<script id="motor">`: el análisis, sin nada de interfaz. Se ejecuta aparte, en un
  *worker*, para que la página no se bloquee. Las palabras vacías están al principio,
  en `STOP_NLTK`, `STOP_AIR` (la lista del cuaderno) y `STOP_EXTRA`.
- El segundo, la lectura de los distintos formatos. Si una base de datos cambia el
  nombre de sus columnas, se añade en `COLS`.
- El tercero, la interfaz y las figuras.

Los artículos de `cistus-ejemplo.csv` tienen licencia CC BY; la columna `License`
indica cuál. Si se añaden otros, hay que comprobar antes que también la tengan.

## Optimizador de extracciones

Planifica y analiza estudios de superficie de respuesta: diseños Box-Behnken,
central compuesto, Doehlert, factoriales y de cribado, con dos a siete factores y
las respuestas que se quieran. Lee Excel, CSV o una tabla pegada, y exporta un
informe en Word, las tablas en Excel, las figuras (PNG, TIFF y SVG con el ancho y
la resolución de la revista) y el código en R y Python que repite el análisis.
Todo se calcula en el navegador.

Nace de otro cuaderno de Python del grupo, para diseños Box-Behnken. Sus autores
originales son también Fernando Borrás-Rocher, Enrique Barrajón-Catalán y Vicente
Micol, que figuran también como autores en la cita.

El archivo tiene cuatro bloques de código:

- `<script id="motor">`: estadística, diseños, ajuste de modelos y optimización, sin
  nada de interfaz. Los diseños están en `DES`; para añadir otro basta con dar sus
  puntos codificados y entre cuántos factores vale.
- El segundo, la lectura de tablas y la escritura de Excel, Word, PNG y TIFF.
- El tercero, las figuras. Los colores están al principio, en `RAMP` y `TH`.
- El cuarto, la interfaz y los textos del artículo (`methods` y `results`).

El motor se ha contrastado con R 4.3.3. Si se cambia, conviene descargar el código
en R del ejemplo, ejecutarlo y comprobar que los números siguen coincidiendo.

Los datos de `pera-ejemplo.csv` son la tabla 3 de
[Nour et al. (2026)](https://doi.org/10.3390/molecules31111938), con licencia
CC BY 4.0. Los datos propios del laboratorio no deben subirse aquí: el repositorio
es público.

## Base de datos de actividad antibacteriana

`antibacterianos/index.html` recoge 174 medidas de actividad y 68 productos
naturales antibacterianos. No es una revisión sistemática: son las tablas de
tres artículos publicados en acceso abierto con licencia CC BY, transcritas y
normalizadas. Los firman, además de Francisco Javier Álvarez-Martínez, Enrique
Barrajón-Catalán, Fernando Borrás-Rocher, Vicente Micol y Juan Carlos Rodríguez;
los cinco figuran como autores de la base de datos. La página da los autores de
cada artículo y pide citar también esos artículos.

| Fuente | Qué aporta |
|---|---|
| [10.3390/antibiotics12020327](https://doi.org/10.3390/antibiotics12020327) | Tabla 1, 172 CMI de extractos de *Cistus* |
| [10.3390/biomedicines8100405](https://doi.org/10.3390/biomedicines8100405) | Tabla 1, 68 productos naturales con su mecanismo |
| [10.1038/s41598-020-80003-y](https://doi.org/10.1038/s41598-020-80003-y) | las dos CMI₅₀ de *Punica granatum* frente a SARM y SASM |

Las referencias numeradas de esas tablas (`[31]`, `[36]`…) se resolvieron a
citas reales con la API de Crossref, de modo que cada fila enlaza con el estudio
que hizo la medida, no solo con la revisión que la recopiló. Los nombres de las
bacterias se normalizaron (el artículo original escribe «E. hirea» y
«S. montevideo»), y se les asignó la tinción de Gram por género.

### Cómo añadir datos

Los datos van en un `<script type="application/json" id="datos">` dentro del
propio HTML, con esta forma:

```
{"refs":[{"n":31,"doi":…,"autor":…,"anio":…,"titulo":…,"revista":…}, …],
 "act":[{"org":…,"parte":…,"prep":…,"bac":…,"cepa":…,"gram":"+|-",
         "val":12.5,"op":"=","u":"mg/mL","medida":"CMI|CMI50",
         "nota":…,"r":[índices en refs],"comp":"DOI de la recopilación",
         "propio":false}, …],
 "np":[{"prod":…,"org":…,"tipo":…,"esp":…,"mec":…,"diana":…,"uso":…,
        "r":[…],"comp":…,"propio":false}, …]}
```

Para añadir filas: se amplía ese JSON y se regeneran los dos CSV con los mismos
encabezados que usa la página. `propio` marca las medidas hechas en estudios
propios, que la página puede filtrar. **Solo valores leídos en una fuente
verificada: nada estimado ni redondeado a ojo.** Si una fila no tiene
referencia resoluble, es mejor no incluirla.

Las figuras usan dos colores de serie (`--s1` azul para Gram +, `--s2` naranja
para Gram −) comprobados con el validador de paleta de la guía de visualización:
pasan separación por daltonismo y contraste en claro y en oscuro. Si se cambian,
hay que volver a comprobarlos.

## SSbD and LCA Workbench

`ssbd-lca/index.html` está escrita directamente en inglés, sin tabla en
`traduccion/`. El código va en cinco bloques `<script>` separados:

| Bloque | Qué contiene |
|---|---|
| `motor` | Factores de caracterización, fórmulas, cálculo, incertidumbre, sensibilidad y reglas de seguridad. No toca la página, así que se puede probar aparte con Node |
| `ejemplo` | Los datos abiertos de ÖKOBAUDAT y AGRIBALYSE y la paja de arroz de la Albufera, con la fuente de cada número |
| `archivos` | Lectura de CSV y Excel; escritura de Excel, Word y PNG. Sale del Optimizador de extracciones |
| `figuras` | Una función por figura; las mismas sirven para la pantalla, el Word y las descargas |
| `interfaz` | Los siete pasos, los diálogos y las exportaciones |

Reglas del ejemplo:

- Solo datos publicados, leídos en su fuente. No debe llevar resultados sin publicar
  de RiceCycle.
- Lo que no sale de una fuente se marca como supuesto (`q:'ass'`), y la página lo
  dice. Hoy son supuestos la distancia, el rendimiento de la caldera, la humedad
  del residuo prensado, los sólidos del concentrado, el poder calorífico y el
  calor recuperado en el rediseño.
- Un dato que falta se deja vacío. Vacío es un hueco y la página lo enseña: «≥» si
  falta una carga, «≤» si falta un crédito, «~» si faltan de los dos, «No data» si no
  hay nada. Un cero significa que se sabe que es cero.

Si cambia un número del ejemplo, cambian también la figura de su bloque en la
portada y la imagen `img/tarjeta-ssbd-lca.png`, que están dibujadas con sus
resultados.

Los factores de caracterización, normalización y ponderación son los del método
Environmental Footprint 3.1 del Joint Research Centre. La electricidad por países
sale de GMEF 1.3.0 (CC BY 4.0, <https://doi.org/10.5281/zenodo.25440941>) y solo cubre
el clima. `OPEN_BG` reúne 64 procesos genéricos de ÖKOBAUDAT 2024-III (BBSR, Alemania;
uso libre citando la fuente), con 10 de las 16 categorías, y 60 productos agrarios de
AGRIBALYSE 3.1.1 (ADEME, Licence Ouverte), con las 16. Van redondeados a cinco cifras
significativas; no hay que editarlos a mano. No se incluyen conjuntos de datos de
ecoinvent ni de otras bases de pago: cada persona importa los suyos.

La puntuación ponderada se comprobó con la que publica ADEME para 257 productos: la
diferencia mayor es del 0,2 %.

## Cómo añadir una herramienta nueva

1. Crear un repositorio público con su `index.html` y activar GitHub Pages en
   Settings → Pages, con la rama `main` y la carpeta raíz. Queda servida en
   `https://f-j-a-m.github.io/<nombre-del-repositorio>/`.
2. Añadir un bloque `<article class="tool">` en su etapa, dentro de «Las herramientas» de
   `es/index.html`, copiando la estructura de los que ya hay y cambiando el enlace, el
   título, la descripción y el DOI. Si la etapa solo tenía una, quitar la clase `one`.
   Cada uno lleva una figura SVG dibujada con los datos de ejemplo de la herramienta:
   todo en gris y, con la clase `r`, solo lo que resalta el pie. Añadir también su línea
   en «Con qué se han comprobado», su entrada en `hasPart` y su posición en la lupa.
3. Añadir sus textos a `traduccion/portada.txt`, ejecutar `python3 traduccion/generar.py`
   y añadir su dirección a `sitemap.xml`, con las dos variantes de idioma.
4. Escribir su tabla en `traduccion/` y generar la versión en inglés.

## Cómo actualizar el currículum

En `cv/index.html`, copiar un bloque `<div class="ent">` (o un `<li>` en
Publicaciones) y cambiar el contenido. Después, hacer lo mismo en
`en/cv/index.html`.

Al añadir un artículo:

- Va por orden de año, del más reciente al más antiguo. Los de los dos últimos
  años quedan a la vista y los demás, dentro del desplegable, cuyo título indica
  cuántos hay y de qué años.
- El título enlaza a `https://doi.org/…`. Si todavía no hay DOI, va sin enlace.
- Las etiquetas `D1` (primer decil) y `Q1` (primer cuartil) se refieren al factor
  de impacto del JCR y solo se ponen con el dato comprobado: el puesto en la
  categoría, dividido entre el número de revistas, no pasa del 10 % para `D1` ni
  del 25 % para `Q1`. Cada artículo lleva una sola: `D1` ya implica `Q1`. No
  valen SJR, CiteScore ni las webs que recopilan métricas.
- Hay que ajustar las cifras de la cabecera y la fecha del pie. Las mismas cuatro
  cifras están en la página del autor: se cambian en `es/about/index.html` y en
  `traduccion/sobre-mi.txt`, y se regenera la inglesa.
- No se listan *preprints* de artículos ya publicados, correcciones, conjuntos de
  datos ni duplicados. Tampoco los programas y las herramientas depositados en
  Zenodo: tienen DOI propio y aparecen en ORCID como obras, pero no son
  publicaciones del currículum.

Una vez al mes, una tarea programada de Claude compara esta lista con ORCID y
Google Scholar. Si hay novedades, abre una *pull request* para revisarlas; nunca
publica por su cuenta.

El CVN original no debe subirse a este repositorio, que es público: contiene
DNI, domicilio, teléfono y datos de estudiantes. Por eso `.gitignore` excluye
los PDF.

## Licencia y cita de las herramientas

El código de `aireviewer/`, `optimizador-extraccion/`, `antibacterianos/` y
`ssbd-lca/` tiene licencia MIT; cada carpeta incluye su `LICENSE`. No cubre los textos de la portada,
la página del autor y el currículum ni los datos de ejemplo, que conservan la suya. Los datos de
`antibacterianos/` proceden de artículos con licencia CC BY 4.0 y se ofrecen con
esa misma licencia, no con la MIT.

Cada herramienta ofrece su cita en texto, BibTeX y RIS. AIReviewer pide citar el
artículo; las demás, la propia herramienta. En esas, el DOI de Zenodo está en
`DOI`, en el último bloque de código de su `index.html`. SSbD and LCA Workbench
todavía no está depositada en Zenodo y se cita por su dirección. El mismo DOI vale para
las dos versiones de idioma: el depósito de Zenodo lleva el título en los dos,
porque la página inglesa cita la herramienta con su nombre en inglés.

| Depósito en Zenodo | DOI de todas las versiones |
|---|---|
| AIReviewer | [10.5281/zenodo.25572572](https://doi.org/10.5281/zenodo.25572572) |
| Extraction Optimizer / Optimizador de extracciones | [10.5281/zenodo.25572535](https://doi.org/10.5281/zenodo.25572535) |
| Antibacterial activity of natural products / Actividad antibacteriana | [10.5281/zenodo.25580263](https://doi.org/10.5281/zenodo.25580263) |
| MIC Plate Analyzer / Analizador de placas MIC | [10.5281/zenodo.25572525](https://doi.org/10.5281/zenodo.25572525) |
| CuONP Synthesis Calculator / Calculadora de síntesis de CuONPs | [10.5281/zenodo.25572530](https://doi.org/10.5281/zenodo.25572530) |

Cada DOI de la tabla apunta a todas las versiones; al publicar una nueva, Zenodo
le da además el suyo. `CITATION.cff` recoge estos datos para el botón «Cite this
repository» de GitHub; hay que actualizarlo al publicar una versión.

## Uso de inteligencia artificial

Las herramientas están programadas con ayuda de Claude, un modelo de
inteligencia artificial de Anthropic. Los créditos de cada página lo dicen.
Del contenido responde Francisco Javier Álvarez-Martínez.
