# Ficha del artículo

Creada el 29 de octubre de 2026 desde `plantillas/FICHA.md` de la skill `redactar-articulo`, antes del primer borrador. Gabriel no está disponible. Lo que habría que preguntarle está en `docs/PREGUNTAS.md` con el valor elegido mientras tanto, y acá se marca **[provisorio]**.

## Lugar y límites

- **Lugar.** ICASSP 2027, conferencia principal.
- **Páginas.** Cuatro de cuerpo con figuras y tablas, y una quinta solo con referencias. **[provisorio]**
- **Resumen.** La plantilla lo limita por altura. Unas 170 palabras como tope. **[provisorio]**
- **Kit.** `paper/spconf.sty` y `paper/IEEEbib.bst`, del kit oficial de ICASSP.
- **Anónimo.** Doble ciego. El benchmark que se reanaliza es de los mismos autores y ya está publicado, así que se lo cita en tercera persona con `\todo{cita del benchmark}`. E-PANNs es de dos coautores y se cita como cualquier otro. El código va con `\todo{enlace anónimo}`.
- **Material suplementario.** No se usa. El cuerpo es autocontenido.

## El artículo

- **Borrador vigente.** Ninguno. Se escribe desde cero en `paper/paper_v1.tex`.
- **Contenido.** Fijo, en `docs/CONTENIDO.md`. La skill se ocupa de la prosa.
- **Relación con trabajo propio previo.** El benchmark ya publicó las cifras agregadas. Lo nuevo es el reanálisis por grupos de fragmentos, el umbral elegido en otras sesiones y el bootstrap por segmento (PREGUNTAS 1).
- **Qué se fijó antes de ver los datos.** Nada. El análisis es exploratorio y el artículo lo dice.

## Cómo se compila y se controla

- **Compilación.** Esta carpeta es un clon del repo privado `gbibbo/claude-skills` en la rama de esta prueba. Cada push que toca `paper/` dispara `.github/workflows/paper.yml`, que compila todos los `paper/*.tex` y guarda en el artefacto `paper-pdf` los PDF, una imagen por página (`pages/<nombre>-<n>.png`) y el texto por página. Se espera con `gh run watch <id> -R gbibbo/claude-skills` y se baja con `gh run download <id> -R gbibbo/claude-skills -n paper-pdf -D <carpeta nueva>`.
- **Páginas.** `python -I <skill>/scripts/paginas_pdf.py <pdf> "References" --hasta 4`.
- **Dónde queda el PDF.** El artefacto de la corrida y una copia en `entrega/` de esta carpeta.
- **Corpus del lugar.** Ya está armado. La mitad para aprender el género está en `corpus_genero/` (un JSON por artículo, con resumen e introducción) y junta en `corpus_genero/textos.md`. La otra mitad es del jurado y no se lee.
