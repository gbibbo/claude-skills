# Fuentes del catálogo

Inventario de las guías de las que salen las reglas, con lo que aporta cada una, cómo se la cita y qué quedó afuera. Bajadas y leídas el 11 de noviembre de 2026.

## Las seis fuentes

| Etiqueta | Fuente | Idioma | Qué aporta | Cómo se cita |
| --- | --- | --- | --- | --- |
| `rae` | Real Academia Española y Asociación de Academias de la Lengua Española, *Guía panhispánica de lenguaje claro y accesible*, 2024. PDF en asale.org | Español | La norma y las recomendaciones lingüísticas del español (gramática, sintaxis, discurso, semántica, ortografía) | Página impresa. Es la página del PDF menos 2 |
| `agesic` | Agesic (Uruguay), *Guía de Lenguaje claro*, 29 de septiembre de 2026. Páginas en gub.uy | Español | El marco de la norma ISO 24495-1 (los cuatro principios), el lector, la estructura, las pautas de redacción y cómo se evalúa un texto | Nombre de la sección en la dirección de la página |
| `ec_es` | Comisión Europea, Dirección General de Traducción, *Cómo escribir con claridad*, edición de 2012. PDF en op.europa.eu | Español | Diez consejos operativos, con ejemplos en español y los falsos amigos | Página del PDF |
| `sec` | U.S. Securities and Exchange Commission, *A Plain English Handbook*, 1998. PDF en sec.gov | Inglés | Método para reescribir un documento existente, con ejemplos de antes y después, y diseño | Página impresa. Es la página del PDF menos 6 |
| `federal` | *Federal Plain Language Guidelines* (Estados Unidos), versión del repositorio GSA/plainlanguage.gov | Inglés | Reglas de organización, oración y palabra para textos que obligan, y cómo probar un texto con lectores | Nombre del archivo de la guía |
| `govuk` | Government Digital Service (Reino Unido), *Writing to GOV.UK standards*, pautas de redacción. Páginas en guidance.publishing.service.gov.uk | Inglés | Criterios operativos para información pública en la web (lenguaje, estructura, títulos, resúmenes, tono, enlaces) | Nombre de la sección |

Las direcciones exactas están en `scripts/bajar_fuentes.py`, que vuelve a bajar todo.

## La norma ISO 24495-1

La norma internacional de lenguaje claro (2023) es de pago y no se leyó. Su definición y sus cuatro principios (pertinencia, encontrabilidad, comprensibilidad y utilidad) se toman de la guía de Agesic, que se basa en ella y es de acceso libre. Ninguna regla de este catálogo cita una página de la norma.

## Cómo leer una referencia

Al pie de cada regla, «RAE p. 100» es la página 100 del libro, y «Agesic (preferir-voz-activa)» es la sección de la guía con ese nombre en su dirección. Para cada regla y cada fuente, `citas.jsonl` guarda una cita textual de entre 8 y 30 palabras y su localizador en el texto extraído (para los PDF, el número de página del archivo y no el impreso).

La cita respalda la regla. El **límite** de cada regla resume con nuestras palabras la excepción que la fuente le pone en ese mismo pasaje o cerca, y no tiene cita propia. Un ejemplo marcado «la corrección es nuestra» trae el texto oscuro de la fuente y una versión clara que la fuente no da.

## El control

`python -I scripts/verificar_citas.py` comprueba que cada regla tenga cita y, si están los textos de las fuentes, que cada cita aparezca palabra por palabra en su tramo. El 11 de noviembre de 2026 pasaron las 510 citas de las 93 reglas.

Los textos de las fuentes no están en el repo, porque varias tienen derechos reservados. `python scripts/bajar_fuentes.py` las baja a `_fuentes/` y las pasa a texto. Necesita `pypdf`. Al cambiar el catálogo se corre el control, y si se agrega una regla se agrega su cita a `citas.jsonl`.

## Lo que quedó afuera, y por qué

- **La versión inglesa de la guía de la Comisión Europea** (*How to write clearly*). El PDF no trae tabla de caracteres y el texto no se extrae de forma verificable. Sus reglas comunes ya están por la versión española.
- **La tipografía de imprenta** (familias de letra, cuerpos, columnas, color). Las fuentes dan valores distintos según el medio, y quien usa la skill casi nunca compone la página. Quedó una sola regla general (V-04).
- **Lo propio de un sitio web** (buscadores, formatos de publicación, PDF) y **la accesibilidad que no pasa por el texto** (lengua de señas, braille, audiodescripción).
- **Las pautas de lectura fácil** de la RAE más estrictas que el lenguaje claro (oraciones del largo de un verso, evitar toda sigla). La propia guía advierte que lectura fácil y lenguaje claro no son lo mismo. Aparecen como cifra de referencia en las heurísticas.
- **La ortografía sin efecto en la claridad.**

## Otras referencias del proyecto de ley, sin usar

El proyecto de ley uruguayo cita además la Plain English Campaign y su Crystal Mark (Reino Unido), el memorando presidencial de 1998 y la Plain Writing Act de 2010 (Estados Unidos), el *Manual de estilo del lenguaje administrativo* (España, 1990), la iniciativa Lenguaje Ciudadano (México, 2004), el programa Ley Fácil (Chile, 2008) y la Red de Lenguaje Claro (Argentina, 2017). Son campañas, leyes o manuales que no se buscaron. La Red Panhispánica de Lenguaje Claro y Accesible (2022) es la que produjo la guía de la RAE. Si alguna vez se amplía el catálogo, el manual mexicano y el español son los candidatos.
