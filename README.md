# f-j-a-m.github.io

Página personal de Francisco Javier Álvarez-Martínez, Investigador Principal y
Daniel Carasso Fellow en el IDiBE de la Universidad Miguel Hernández.

Se publica con GitHub Pages en <https://f-j-a-m.github.io>.

## Qué hay aquí

Dos páginas, cada una en un único archivo con el HTML y los estilos dentro:

- `index.html`, la portada.
- `cv/index.html`, el currículum, servido en <https://f-j-a-m.github.io/cv/>.

No hay dependencias, ni instalación, ni paso de compilación: editar el archivo y
guardarlo es todo lo que hace falta para cambiar la página.

La portada presenta las líneas de trabajo y enlaza las herramientas de cálculo
para el laboratorio, que viven en sus propios repositorios y se sirven como
subcarpetas de este dominio:

| Herramienta | Repositorio | Dirección |
|---|---|---|
| Analizador de placas MIC | [`analizador-mic`](https://github.com/F-J-A-M/analizador-mic) | <https://f-j-a-m.github.io/analizador-mic/> |
| Calculadora de síntesis de CuONPs | [`calculadora-cuonps`](https://github.com/F-J-A-M/calculadora-cuonps) | <https://f-j-a-m.github.io/calculadora-cuonps/> |

## Cómo añadir una herramienta nueva

1. Crear un repositorio público con su `index.html` y activar GitHub Pages en
   Settings → Pages, con la rama `main` y la carpeta raíz. Queda servida en
   `https://f-j-a-m.github.io/<nombre-del-repositorio>/`.
2. Añadir una tarjeta más en la sección «Herramientas» de este `index.html`,
   copiando la estructura de las que ya hay y cambiando el enlace, el título y
   la descripción.

## Cómo actualizar el currículum

En `cv/index.html`, copiar un bloque `<div class="ent">` (o un `<li>` en
Publicaciones) y cambiar el contenido.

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
- Hay que ajustar las cifras de la cabecera y la fecha del pie.
- No se listan *preprints* de artículos ya publicados, correcciones, conjuntos de
  datos ni duplicados.

Una vez al mes, una tarea programada de Claude compara esta lista con ORCID y
Google Scholar. Si hay novedades, abre una *pull request* para revisarlas; nunca
publica por su cuenta.

El CVN original no debe subirse a este repositorio, que es público: contiene
DNI, domicilio, teléfono y datos de estudiantes. Por eso `.gitignore` excluye
los PDF.

## Líneas de investigación

- Valorización de subproductos agrícolas para el desarrollo sostenible.
- Antimicrobianos de origen natural frente a bacterias resistentes a los
  antibióticos.
- Compuestos bioactivos de origen natural con capacidad antioxidante y
  aplicaciones cosméticas, nutracéuticas y de otros tipos.

## Perfiles

- ORCID: <https://orcid.org/0000-0002-5275-1282>
- Google Scholar: <https://scholar.google.es/citations?user=MjYBDNQAAAAJ&hl=es>
