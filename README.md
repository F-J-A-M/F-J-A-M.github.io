# f-j-a-m.github.io

Página personal de Francisco Javier Álvarez-Martínez, Investigador Principal y
Daniel Carasso Fellow en el IDiBE de la Universidad Miguel Hernández.

Se publica con GitHub Pages en <https://f-j-a-m.github.io>.

## Qué hay aquí

Catorce páginas, cada una en un único archivo con todo dentro:

- `index.html`, la portada.
- `cv/index.html`, el currículum, servido en <https://f-j-a-m.github.io/cv/>.
- `en/index.html` y `en/cv/index.html`, las versiones en inglés de las dos
  anteriores, servidas en <https://f-j-a-m.github.io/en/> y
  <https://f-j-a-m.github.io/en/cv/>.
- `ricecycle/index.html`, la página del proyecto RiceCycle, solo en inglés, servida en
  <https://f-j-a-m.github.io/ricecycle/>.
- `navidad/index.html`, la felicitación de Navidad, servida en
  <https://f-j-a-m.github.io/navidad/>. No está enlazada desde la portada.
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
- `extraction-planner/index.html`, Extraction Planner, el planificador de
  extracciones vegetales de principio a fin, solo en inglés, servido en
  <https://f-j-a-m.github.io/extraction-planner/>. El ejemplo del orujo de pera va
  dentro.
- `aireviewer/en/index.html`, `optimizador-extraccion/en/index.html` y
  `antibacterianos/en/index.html`, las versiones en inglés de las tres
  herramientas de este repositorio, generadas desde las españolas (ver «Versión
  en inglés»). La última lleva al lado sus dos CSV con las columnas en inglés.

No hay dependencias, ni instalación, ni paso de compilación: editar el archivo y
guardarlo es todo lo que hace falta para cambiar la página.

La portada presenta el proyecto en curso y las herramientas, primero las de uso más general y las que
más se prestan a citarse, y después las líneas de trabajo y el currículum. AIReviewer, el Optimizador de extracciones, el Extraction Planner, la base de datos
antibacteriana y SSbD and LCA Workbench están en este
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
| Extraction Planner | este, en `extraction-planner/` | solo en inglés | <https://f-j-a-m.github.io/extraction-planner/> |

## Versión en inglés

La portada y el currículum están en español y en inglés, en archivos separados.
**Cualquier cambio en uno hay que hacerlo también en el otro.** Las publicaciones
son iguales en los dos, salvo los textos de ayuda de `D1` y `Q1`.

Las herramientas son distintas: su versión en inglés no se escribe a mano, sino
que la **genera un programa** a partir de la española, para que el código de
cálculo sea exactamente el mismo en los dos idiomas.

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
  el bloque `application/ld+json` de las portadas y los currículums.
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

Si cambia un número del ejemplo, cambian también la figura de su bloque en las dos
portadas y la imagen `img/tarjeta-ssbd-lca.png`, que están dibujadas con sus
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

## Extraction Planner

Planifica una extracción vegetal entera: el pretratamiento que pide la materia
prima, el disolvente, la técnica, las condiciones, la cinética, el número de
etapas, el balance de masa y la limpieza, y al final escribe el protocolo, el
párrafo de materiales y métodos y las figuras del artículo. Está solo en inglés,
como SSbD and LCA Workbench, y todo se calcula en el navegador.

Cubre lo que queda fuera del Optimizador de extracciones: este planifica lo que
hay que hacer antes del diseño de experimentos y lo que viene después, y le pasa
los factores y sus rangos en un CSV; el Optimizador ajusta la superficie de
respuesta y busca el óptimo.

El archivo tiene cuatro bloques de código, más uno corto en la cabecera que
apila las tablas estrechas cuando no caben:

| Bloque | Qué contiene |
|---|---|
| `motor` | Disolventes, materias primas, familias de compuestos, técnicas, distancia de Hansen, ajuste de la esfera, cinéticas, etapas y balance. No toca la página, así que se puede probar aparte con Node |
| `archivos` | Lectura de CSV y Excel; escritura de Excel, Word, PNG y TIFF. Es el mismo del Optimizador de extracciones, copiado tal cual con sus comentarios en español, para que un arreglo en uno se pueda pegar en el otro |
| `figuras` | Una función por figura; las mismas sirven para la pantalla, el Word y las descargas |
| `interfaz` | Las siete secciones, el asistente de cinco preguntas, los diálogos, el ejemplo y las exportaciones |

La página separa tres clases de contenido y lo dice en «How it works»:

1. Datos con fuente. Los parámetros de Hansen, los puntos de ebullición, las
   permitividades y los límites de disolvente residual de la ICH salen de las 26
   referencias del final, todas comprobadas en Crossref antes de usarlas.
2. Reglas de la propia página. Las ventanas de temperatura y de disolvente por
   familia de compuestos, la puntuación de las técnicas y la bandera de seguridad
   (`ok`, `care`, `avoid`) son criterios de la página, no de una norma: no se
   presentan como clases CHEM21 ni como rendimientos previstos.
3. Lo que mide quien la usa. Nunca se rellena solo: una casilla vacía es un hueco
   y el balance lo marca con «≥» en vez de inventarse el número.

Reglas que conviene no romper al tocarla:

- La guía de microondas va por la permitividad relativa ε, con los tramos
  declarados como regla de andar por casa. No se usan valores de tan δ: no se
  encontró una fuente fiable para la mayoría de los disolventes.
- El radio de la esfera de Hansen se pone a medio camino entre el disolvente
  bueno más lejano y el malo más cercano. Cualquier radio entre los dos clasifica
  igual de bien el cribado, y el optimizador devuelve el más pequeño, que hace
  parecer enormes los RED de fuera.
- Un ajuste cinético con R² por debajo de 0,5 no es un ajuste: la página no
  dibuja la curva, no da rendimiento de equilibrio ni t95, y el párrafo de
  métodos dice que ningún modelo sirvió.

Reglas del ejemplo:

- Solo datos publicados, leídos en su fuente. Los números medidos del orujo de
  pera son de [Nour et al. (2026)](https://doi.org/10.3390/molecules31111938),
  CC BY 4.0, el mismo artículo del ejemplo del Optimizador de extracciones; el
  cribado de disolventes es la tabla de curcuminoides de
  [Novaes et al. (2023)](https://doi.org/10.3390/plants12163008), CC BY 4.0, y la
  página avisa de que es otro sistema.
- Lo que no sale de una fuente se marca como supuesto en la tabla de la ruta. Hoy
  lo son los rendimientos de cada operación, que son los que trae la página por
  defecto.
- El ejemplo deja a la vista dos incoherencias reales en vez de taparlas: la
  cinética pasa por un máximo y cae, y el extracto publicado lleva más fenoles
  que los que la fuente atribuye a la materia prima. La página las señala.

Si cambia un número del ejemplo, cambian también la figura de su bloque en las dos
portadas y la imagen `img/tarjeta-extraction-planner.png`, que están dibujadas con
sus resultados.

## Cómo añadir una herramienta nueva

1. Crear un repositorio público con su `index.html` y activar GitHub Pages en
   Settings → Pages, con la rama `main` y la carpeta raíz. Queda servida en
   `https://f-j-a-m.github.io/<nombre-del-repositorio>/`.
2. Añadir un bloque `<article class="tool">` más en la sección «Herramientas» de
   `index.html` y de `en/index.html`, copiando la estructura de los que ya hay y
   cambiando el enlace, el título, la descripción y el DOI. Cada uno lleva una
   figura SVG dibujada con los datos de ejemplo de la herramienta: puntos y líneas
   en gris y, en rojo, solo lo que cuenta el pie.
3. Añadir su dirección a `sitemap.xml`, con las dos variantes de idioma.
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
  cifras están en la portada, en los dos idiomas.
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

El código de `aireviewer/`, `optimizador-extraccion/`, `antibacterianos/`,
`ssbd-lca/` y `extraction-planner/` tiene licencia MIT; cada carpeta incluye su `LICENSE`. No cubre los textos de la portada
y el currículum ni los datos de ejemplo, que conservan la suya. Los datos de
`antibacterianos/` proceden de artículos con licencia CC BY 4.0 y se ofrecen con
esa misma licencia, no con la MIT.

Cada herramienta ofrece su cita en texto, BibTeX y RIS. AIReviewer pide citar el
artículo; las demás, la propia herramienta. En esas, el DOI de Zenodo está en
`DOI`, en el último bloque de código de su `index.html`. SSbD and LCA Workbench y
Extraction Planner todavía no están depositadas en Zenodo y se citan por su dirección. El mismo DOI vale para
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

## Líneas de investigación

- Valorización de subproductos agrícolas para el desarrollo sostenible.
- Antimicrobianos de origen natural frente a bacterias resistentes a los
  antibióticos.
- Compuestos bioactivos de origen natural con capacidad antioxidante y
  aplicaciones cosméticas, nutracéuticas y de otros tipos.

## Perfiles

- ORCID: <https://orcid.org/0000-0002-5275-1282>
- Google Scholar: <https://scholar.google.es/citations?user=MjYBDNQAAAAJ&hl=es>
