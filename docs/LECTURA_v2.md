# Lectura incremental de control del v2

Hecha el 28 de octubre de 2026 de a un párrafo, leyendo como un revisor de ICASSP que no conoce el trabajo. **No se hizo sobre el PDF compilado**, porque en esta máquina no hay LaTeX. Se hizo sobre el texto plano del cuerpo que escribe `tools/estimar_paginas.py paper/paper_v2.tex --salida tools/salida/texto_v2.txt`, con los párrafos rotulados de [P1] a [P25] y los flotantes donde están en el `.tex`. Hay que repetirla sobre el PDF cuando se compile. Además de las marcas de vuelta atrás, salto y desorden, se usó la marca nueva de **registro** («El registro» de la skill), una oración que le explica al revisor lo que sabe, dice una verdad obvia, usa una palabra de la calle donde hay un término o un número, lleva una etiqueta de fuerza o repite una oración del v7 de ERC-LM.

## Marcas de registro del v1 que el v2 corrige

Son las que llevaron a rehacer el texto entero. Cada una se buscó en todo el v1 y el conteo está en `tools/salida/registro_v1_v2.txt`.

| Dónde en el v1 | Marca | Cómo queda en el v2 |
| --- | --- | --- |
| Resumen, primera oración | Registro, verdad obvia. «Devices that listen in homes must know when a person speaks» | «In domestic recordings, part of the speech comes from a television (TV).» |
| Intro P1 | Registro, define F1 («the harmonic mean of precision and recall») | «the constant answer "speech" reaches an F1 of 0.972, which none of eight off-the-shelf detectors exceeds» |
| Intro P1 | Registro, palabras llanas. «a television (TV) that also talks», «fail to hear speech in a home, or hear it but…», «anyone who deploys» | «television (TV) audio that carries speech of its own», «its scores do not separate speech from household sounds». La frase de los remedios ya no nombra a un lector genérico |
| Intro P2 | Registro, define AUROC por su interpretación probabilística, y copia «passes through three steps» del v7 | «measured by the area under the ROC curve (AUROC)». El párrafo abre con «The three causes act at successive stages of a clip-level decision» |
| Intro P3 | Registro, «The decisive control», «a TV problem cannot pass for a hearing problem» y «This leads to three research questions, one per step» | «AUROC between live-speech and background clips does not depend on how TV is labelled, so a low value there cannot be an effect of the definition.» Las preguntas siguen sin anuncio |
| RQ1 y RQ2 | Registro, «the detectors hear speech» y la definición de BA dentro de la pregunta | RQ1 nombra la medida y sus dos ramas. BA se expande una vez en la introducción y RQ2 la usa sin definirla |
| Trabajo relacionado | Registro, verdades obvias y glosas de lo conocido. «needs a score that rises with speech…», «a small neural network», «output text with timestamps», «10-s YouTube clips…», «A score becomes a decision only through a threshold…» | Cada antecedente dice solo su mecanismo o su hallazgo. RQ2 abre con el problema que estudió Saerens, el corrimiento de las probabilidades a priori |
| Método, abordaje | Registro, copia «The three questions dictate four choices» del v7 | Cada decisión abre por su pregunta sin anuncio previo |
| Resultados RQ1 | Registro, «almost perfectly», «(inference)», «(hypothesis)» dos veces y «hear» | Cifras y verbos («likely understates», «We conjecture», «possibly») |
| Resultados RQ2 | Registro, punto 6. «The cause is the scale of the scores. The pipeline that runs Silero VAD…» presentaba la segunda logística y el softmax como hallazgo, con «(evidence)» y «(evidence for the mechanism, not for its size)» | El pipeline del benchmark se cuenta una vez en el método (3.2) con su efecto en la escala y en el ordenamiento. En resultados, «For Silero VAD and AST the loss follows from the pipeline's rescaling (Sec. 3.2).» E-PANNs queda como el único caso que dice algo de un detector, con su conjetura |
| Resultados RQ3 | Registro, «Telling a person in the room from a loudspeaker» | «Separating live from reproduced speech requires evidence about the source» |
| Cierres de resultados | Registro, «So, for RQ1/2/3» del v7 | «RQ1 therefore splits the detectors», «In answer to RQ2, …», «…, which answers RQ3» |
| Resumen y conclusión | Punto 6. La pérdida en 0.5 se atribuía a los detectores | «two through output rescaling in the benchmark pipeline» en el resumen y «as run in the benchmark, for the last two through the pipeline's rescaling» en la conclusión. El límite del v1 sobre el pipeline sale porque ya está en el método |

## Marcas encontradas en la lectura del v2 y corregidas

| Dónde | Marca | Corrección |
| --- | --- | --- |
| Resumen | Salto. CHiME-Home sin glosa | «On the CHiME-Home recordings of a family lounge» |
| Resumen | Desorden. Pasó de 180 a 192 palabras por la frase del pipeline | Se borraron «whether it counts as speech depends on the application», «run without retraining», «of them», «same» y «as a separate condition». Quedó en 176 |
| Intro P1 | Salto. «the eight detectors we reanalyse» antes de decir que el artículo reanaliza un benchmark (P3) | «none of eight off-the-shelf detectors exceeds» |
| Intro P1 | Registro. «for this setting», relleno | «Off-the-shelf speech detectors come from three families» |
| Intro P2 | Desorden. El máximo sobre cuadros se decía en P2 y en el método | Queda solo en el método, junto a PANNs, que lo usa en RQ2 |
| Intro P3 | Registro. «makes these traces readable», imagen | «measurable» |
| Trabajo relacionado, RQ1 | Registro. «with different evidence», vago | «detect speech by different mechanisms» |
| Trabajo relacionado, RQ1 | Desorden. El cuadro de 32 ms de Silero estaba acá y en el método | El trabajo relacionado da el mecanismo y el método la configuración |
| Trabajo relacionado, RQ2 | Registro. «The metric interacts with the threshold as well», vago | «The best threshold also depends on the metric.» |
| Método, abordaje | Desorden. Repetía con las mismas palabras el control de la Intro P3 | «For RQ1, AUROC is computed only between live-speech and background clips, whose labels agree under both definitions.» |
| Método, abordaje | Pronombre ambiguo. «its aggregate results» | «the benchmark's aggregate results» |
| Método, datos | Desorden y pronombre. Repetía «the lounge of a family home» de la Intro P1, y «in which» podía remitir al living o a los clips | «4-s clips from a lounge shared by two adults, two children and a TV. In each clip three annotators…» |
| Resultados RQ1 | Desorden. Tercera vez «whose labels do not depend on TV» | Borrada |
| Resultados RQ1 | Afirmación más fuerte que la evidencia. «their remaining errors must arise in…», con E-PANNs en 0.934 | «arise mainly in» |
| Resultados RQ2 | Desorden. «Every Silero score lies at or above 0.5» repetía el método | El dato que confirma el método, «No Silero clip reaches 0.75, as the mapping onto [0.50, 0.73] predicts» |
| Resultados RQ3 | Pronombre ambiguo. «…, which annotating voices … would test» | «Annotating voices in the TV-only clips would test the conjecture.» |
| Conclusión | Registro. «rank clearly worse», intensificador donde hay un número | «reach 0.628 to 0.801» |
| Tabla y figura | Pueden imprimirse arriba de la columna del primer párrafo de RQ1, antes de él | Las leyendas definen grupos, columnas y umbrales, y la nota $^\ddagger$ remite a 3.2, que se imprime antes. Todos sus términos se presentan en la introducción y el método |

Quedan abiertas tres cosas. El resumen tiene 176 palabras contra el tope provisorio de 170, que ICASSP no fija en palabras (PREGUNTAS 3). La cita del benchmark que se reanaliza queda como `\todo{}` porque depende de PREGUNTAS 1. La lectura hay que repetirla sobre el PDF.

## Imagen del lector al final de cada sección

- **Resumen.** En audio doméstico parte de la voz viene de la TV, y el F1 no distingue a ocho detectores de responder siempre «speech». Los etiquetadores ordenan bien la voz en vivo, el umbral de 0.5 le cuesta BA a tres detectores, a dos por el pipeline del benchmark, un umbral de otras sesiones lo corrige y lo que queda es TV.
- **Introducción.** Un detector puede fallar en el ordenamiento, en la regla de decisión o en la definición de la etiqueta, y cada falla deja una huella distinta. Las dos anotaciones de CHiME-Home permiten leer esas huellas, y hay una pregunta por etapa.
- **Trabajo relacionado.** Las tres familias detectan voz con mecanismos distintos, el umbral depende de las probabilidades a priori y de la métrica, F1 premia responder siempre positivo, y quienes estrecharon la definición de voz agregaron información que estos detectores no tienen.
- **Método.** AUROC entre voz en vivo y fondo, BA en tres umbrales, proporción de «speech» por grupo e intervalos por segmento, todo exploratorio. El pipeline del benchmark reescala los puntajes de Silero VAD y de AST, y sus resultados describen el pipeline.
- **Resultados.** Los etiquetadores ordenan la voz en vivo por encima del fondo. El umbral de 0.5 está corrido para tres detectores, dos por el pipeline y E-PANNs por razones propias, y un umbral de otras sesiones lo corrige. Los errores que quedan son TV que ningún umbral separa de la voz en vivo.
- **Conclusión.** Tres respuestas, tres controles con su momento y su porqué, y tres límites.

## Conteo

Salida de `scripts/control_tex.py --prosa` (`tools/salida/control_tex_v2.txt`) con el glosario de `docs/ESQUEMA_v2.md`.

```
Resumen: 176 palabras
    12  ranking
     7  decision rule
    14  definition
     9  live-speech label
     7  live-or-TV label
    11  live-speech clips
    15  TV-only clips
    16  background clips
    17  best threshold
     4  transferred threshold
     7  default threshold
    13  pipeline
Ningún término prohibido en el cuerpo
Prosa sin punto y coma, dos puntos ni guiones largos
```

Prohibidos controlados. Los del v1 (CMF, CMFV, chunk, chunks, scenario, criterion, oracle, optimal threshold, AUC, ROC-AUC, VAD model, non-speech clips, vocal content, system, systems, ASR, target, discrimination, separability, standard threshold, cross-validated) y los nuevos del v2 (wrapper, accept, accepts, reject, rejects, hear, hears, heard, hearing, almost perfectly, loudspeaker, in the room, talks, anyone who, harmonic mean, chance level).

Salida de `scratchpad/scripts/registro.py paper/paper_v1.tex paper/paper_v2.tex` (`tools/salida/registro_v1_v2.txt`). El script rotula «prueba» al primer archivo y «v7» al segundo, que acá son el v1 y el v2.

| Medida | v1 | v2 |
| --- | --- | --- |
| Oraciones | 141 | 124 |
| Largo medio | 23.5 palabras | 24.2 palabras |
| Etiquetas de fuerza | 6 | 0 |
| Palabras llanas | 31 | 0 |
| Definiciones de lo que el lector sabe | 9 | 0 |
| Oraciones del v7 («passes through three steps», «This leads to…», «The three questions dictate…», «So, for RQ» tres veces, «The decisive control») | 7 | 0 |

## Páginas

`scripts/paginas_pdf.py` no se pudo correr porque no hay PDF. `tools/estimar_paginas.py` estima el cuerpo con la geometría de la plantilla de ICASSP y dos supuestos de letra (`tools/salida/paginas_estimadas_v2.txt`).

| Supuesto | v1 | v2 |
| --- | --- | --- |
| Palabras de texto corrido | 3356 | 3055 |
| 9 pt, 60 líneas de 60 caracteres por columna | 3.60 páginas | 3.39 páginas |
| 10 pt, 54 líneas de 54 caracteres por columna | 4.33 páginas | 4.11 páginas |

El v2 ocupa unas 0.2 páginas menos que el v1 en los dos supuestos. Como el v1 compilado entraba justo en cuatro páginas, el v2 debería entrar con margen. Se confirma con `paginas_pdf.py` sobre el PDF.
