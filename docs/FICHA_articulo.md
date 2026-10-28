# Ficha del artículo

Creada el 27 de octubre de 2026 desde `plantillas/FICHA.md` de la skill `redactar-articulo`, antes del primer borrador. Gabriel no estaba disponible. Cada dato que la plantilla pide preguntarle quedó en `docs/PREGUNTAS.md` con el valor que se eligió mientras tanto, y acá se marca **[provisorio]**.

## Lugar y límites

- **Lugar.** ICASSP 2027, conferencia principal, según el pedido de Gabriel. El llamado de 2027 no se consultó, porque la prueba solo permite búsquedas para verificar citas. **[provisorio]** (PREGUNTAS 3).
- **Páginas.** Cuatro páginas de cuerpo con figuras y tablas, y una quinta solo con referencias, como en las ediciones recientes de ICASSP. Los agradecimientos van dentro de las cuatro. **[provisorio]** (PREGUNTAS 3).
- **Resumen.** La plantilla de ICASSP lo limita por altura (unos 80 mm de columna) y no por palabras. Se toma como tope 170 palabras. **[provisorio]** (PREGUNTAS 3).
- **Anónimo.** Doble ciego. El trabajo propio se cita en tercera persona. E-PANNs (Singh, Liu y Plumbley) es de dos coautores y se cita como cualquier otro. El repositorio del benchmark (`github.com/gbibbo/vad_benchmark`) identifica a los autores y no se nombra. El enlace al código queda como `\todo{}` anónimo (PREGUNTAS 5).
- **Material suplementario.** No se usa en el v1. El cuerpo es autocontenido.
- **Fecha de envío.** Desconocida (PREGUNTAS 3).
- **Encaje con el artículo ya publicado del benchmark.** Sin resolver, y es lo primero que hay que decidir (PREGUNTAS 1).

## El artículo

- **Borrador vigente.** `paper/paper_v5.tex` (28 de octubre de 2026), reescrito desde el glosario del área de `docs/ESQUEMA_v5.md` por el comentario de Gabriel sobre el v4 (`docs/COMENTARIOS_GB_v4.md`), con las pasadas de `docs/LECTURA_v5.md` y la revisión de `docs/REVISION_v5.md`. Mismo contenido que el v4. La figura es `paper/figs/grupos_v5.pdf` (`tools/figura_grupos_v5.py`), con los mismos datos y el eje en los términos del v5. Las partes pasan a llamarse discrimination, threshold calibration y target definition. **Borrador anterior.** `paper/paper_v4.tex` (28 de octubre de 2026), reescrito desde `docs/ESQUEMA_v4.md` por el comentario de Gabriel sobre el v3 (`docs/COMENTARIOS_GB_v3.md`), con las pasadas de `docs/LECTURA_v4.md` y la revisión de `docs/REVISION_v4.md`. Mismo contenido que el v3. **Borrador anterior.** `paper/paper_v3.tex` (28 de octubre de 2026), con `paper/refs.bib` y `paper/figs/grupos.pdf`. Solo prosa, con «Cada oración se toma en serio» por los comentarios de Gabriel sobre el v2 (`docs/COMENTARIOS_GB_v2.md`), con el mismo contenido. La lectura literal está en `docs/LECTURA_v3.md`. `paper/paper_v1.tex` y `paper/paper_v2.tex` quedan intactos.
- **Objeto de estudio.** Ocho detectores de voz listos para usar (dos detectores de actividad de voz, dos reconocedores de habla y cuatro etiquetadores de AudioSet), evaluados sin reentrenar sobre 1946 fragmentos de 4 s de CHiME-Home, grabados en el living de una casa de familia.
- **Pregunta general.** Cuando un detector listo para usar falla en una casa, si es porque no oye la voz, porque su regla de decisión está mal puesta o porque la etiqueta define la voz de un modo que el detector no puede seguir.
- **Partes, del mecanismo de una decisión por fragmento.** El detector convierte el audio en un puntaje de voz por cuadro o por fragmento. El máximo sobre los cuadros, comparado con un umbral, da la decisión. La decisión se compara con una etiqueta que fija qué cuenta como voz.

| Parte | Qué es | Huella de un error en las medidas |
| --- | --- | --- |
| Ordenamiento (RQ1) | El puntaje del fragmento ordena los fragmentos con voz por encima de los que no la tienen | AUROC bajo aun entre fragmentos cuya etiqueta no depende de la definición (voz en vivo contra fondo). Errores en todos los grupos |
| Regla de decisión (RQ2) | El máximo sobre los cuadros comparado con un umbral | BA en el umbral por defecto muy por debajo de la BA en el mejor umbral, con el AUROC intacto. La proporción de respuestas «speech» lejos de la proporción de fragmentos con voz. Un umbral elegido en otras grabaciones lo corrige |
| Definición (RQ3) | Qué cuenta como voz en la etiqueta, solo voz en vivo o también la televisión | Errores concentrados en el grupo cuya etiqueta depende de la definición (fragmentos con TV y sin voz en vivo). El AUROC cambia con la etiqueta aunque los puntajes no cambien |

- **Preguntas.** RQ1 (ordenamiento), RQ2 (regla de decisión), RQ3 (definición). Texto completo en `docs/ESQUEMA_v1.md`.
- **Esquema y glosario vigentes.** `docs/ESQUEMA_v5.md`, con el glosario del área. Antes, `docs/ESQUEMA_v2.md`, que remite a `docs/ESQUEMA_v1.md` para las partes y suma al glosario «pipeline» y los prohibidos de registro.
- **Vocabulario congelado.** Ninguno preregistrado. Todo el análisis es posterior a ver el resumen de resultados del benchmark y el artículo lo dice. Se mantienen los nombres de los detectores tal como los publicaron sus autores (WebRTC VAD, Silero VAD, Whisper, PANNs, E-PANNs, AST, PaSST). Los códigos del benchmark CMF y CMFV no se usan en el cuerpo (PREGUNTAS 6).

## Cómo se compila y se controla

- **Compilación.** No hay LaTeX en esta máquina. El `.tex` usa la clase `article` con `spconf.sty` de la plantilla oficial de ICASSP, que hay que copiar a `paper/` antes de compilar con `pdflatex paper_v1 && bibtex paper_v1 && pdflatex paper_v1 && pdflatex paper_v1`. **[provisorio]** (PREGUNTAS 4).
- **Control de páginas.** Sin PDF no corre `scripts/paginas_pdf.py`. Mientras tanto `tools/estimar_paginas.py` estima las columnas que ocupa el cuerpo con la geometría de `spconf.sty`. Con PDF, `python -I .claude/skills/redactar-articulo/scripts/paginas_pdf.py paper/paper_v1.pdf "Acknowledg" "References" --hasta 4`.
- **Control del glosario.** `python -I .claude/skills/redactar-articulo/scripts/control_tex.py paper/paper_v1.tex --terminos ... --prohibidos ...` con las listas de `docs/ESQUEMA_v1.md`.
- **Dónde se deja el PDF.** `paper/paper_v1.pdf` cuando se compile. **[provisorio]** (PREGUNTAS 4).
- **Reglas del proyecto.** No hay `CLAUDE.md` en este repo. Rigen las de la skill.
- **Datos.** Los números del artículo salen de `tools/analisis.py` y `tools/analisis_partes.py`, que leen solo las etiquetas y las máscaras por umbral de `vad_benchmark/` (sin ejecutar su código). Las salidas quedan en `tools/salida/`.

## Lecturas de ejemplo

- Para ICASSP ya está hecha en `.claude/skills/redactar-articulo/referencias/lecturas_icassp.md` (Graves 2013, Hershey 2017 y Chen 2014). No se repitió.
