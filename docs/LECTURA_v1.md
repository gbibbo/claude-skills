# Lectura incremental de control del v1

Hecha el 27 de octubre de 2026 de a un párrafo, como un lector que no conoce el trabajo. **No se hizo sobre el PDF compilado**, porque en esta máquina no hay LaTeX. Se hizo sobre el texto plano del cuerpo que escribe `tools/estimar_paginas.py --salida tools/salida/texto_v1.txt`, con un rótulo por párrafo ([P1] a [P24]) y los flotantes en el lugar donde están en el `.tex`. Para leer los flotantes donde LaTeX podría imprimirlos se usó la ubicación estimada del mismo script (sección Páginas). La lectura hay que repetirla sobre el PDF cuando se compile.

## Marcas encontradas y corregidas

| Dónde | Marca | Corrección |
| --- | --- | --- |
| Resumen | Salto. «AudioSet taggers» nombra el objeto sin decir qué es | «four general-purpose audio taggers» |
| Resumen | Salto. «their scores sit in a narrower range», más angosto que qué | «because their scores sit too low or too high for it» |
| Resumen | Salto. «The remaining false alarms are almost all TV clips» vale para los etiquetadores y no para WebRTC (85%) | «The taggers' remaining false alarms» |
| Intro P2 | Desorden. Cerraba repitiendo los tres remedios del final de P1 | Se borraron las tres frases |
| Trabajo relacionado, RQ1 | Salto. «Neither reports an evaluation in homes» y «not as speech detectors» no estaban verificadas | Borradas |
| Trabajo relacionado, RQ2 | Salto. Saerens citado sin decir qué tomamos de él | «Instead of estimating priors, we transfer a threshold from other recordings of the same home» |
| Trabajo relacionado, RQ2 | Desorden. «We therefore report BA and choose thresholds on other recordings» repetía el abordaje | Borrada |
| Método, abordaje | Vuelta atrás. «the other six recording sessions» y «the 58 recording segments» se usaban antes de que Datos los presentara | El abordaje no da cifras, Datos las presenta |
| Método, abordaje | Vuelta atrás. Los intervalos entre corchetes de Resultados no tenían notación declarada | «the 95% intervals, given in brackets» |
| Método, detectores | Salto. «The clip score is the highest frame score» no vale para AST, PaSST y E-PANNs, que dan una salida por clip | «For detectors with frame outputs…» |
| Método, detectores | Regla de prosa. Dos puntos en «Code and per-clip decisions: …» | «Code and per-clip decisions are at …» |
| Resultados RQ1 | Salto. El AUROC de Silero (0.801) iba como número sin causa | Causa con bisagra a la Sec. 4.2 (rango estrecho cubierto por cuatro umbrales), rotulada como inferencia |
| Resultados RQ1 | Pronombre ambiguo, «Silero VAD ranks them less well» | «separates the two groups less well» |
| Resultados RQ2 | Salto. Abría con «Since the taggers rank well» y después trataba a Silero, que no es etiquetador | «For the five detectors with scores…» |
| Resultados RQ2 | Vuelta atrás. «pipeline» aparecía sin presentación | «The pipeline that runs Silero VAD in this evaluation…» |
| Resultados RQ2 | Desorden. Un párrafo trataba el umbral transferido y F1 | Dos párrafos, con la bisagra «F1 would have hidden this step» |
| Resultados RQ2 | Ganancia del umbral transferido sin intervalo (`\todo`) | Se agregó el umbral transferido dentro del bootstrap. AST +17.5 [12.1, 23.0], E-PANNs +19.2 [14.8, 22.9]. El de Silero incluye el cero, +12.0 [−3.8, 20.0], y la frase lo dice con su causa |
| Resultados RQ3 | Número que no mueve el argumento, «252 of 255 for AST» | Fuera |
| Resultados RQ3 | Desorden. Repetía los 83 a 90% y 0 a 3% de RQ1 | Remite a la figura |
| Resultados RQ3 | Salto. «respond to what the TV plays as they respond to speech» afirmaba más que el AUROC entre TV y fondo | «what the TV plays raises their speech score» |
| Resultados RQ3 | Salto. «such as a detector of media sound [n]», cita sin glosa en resultados | «the media-sound detector of Papayiannis et al.», presentado en el trabajo relacionado |
| Resultados RQ3 | Orden de cifras confuso en el AUROC entre voz en vivo y TV | Reordenado, etiquetadores primero con PaSST como máximo |
| Conclusión | Faltaba un límite. El umbral transferido viene de la misma casa | Agregado |
| Todo el cuerpo | Términos prohibidos, «systems» y «target» | «the detectors as run here» y «one enrolled speaker» |
| Tabla y figura | Pueden imprimirse arriba de la columna del primer párrafo de RQ1, antes de él | Las leyendas definen grupos, columnas y umbrales. Todos sus términos se presentan en el método, que se imprime antes |

Quedan abiertas dos cosas. La introducción no dice al final de P2 cuál de las tres partes importa más, como pide el plan de la skill, porque P1 ya dice qué remedio pide cada una y repetirlo era un desorden. El resumen tiene 180 palabras contra el tope provisorio de 170.

## Imagen del lector al final de cada sección

- **Resumen.** En una casa, ocho detectores listos para usar no se distinguen de responder siempre «speech». Los etiquetadores oyen la voz, tres detectores tienen el umbral corrido por la escala de sus puntajes y lo que queda es la TV.
- **Introducción.** Una detección por clip pasa por el ordenamiento del puntaje, la regla de decisión y la definición de la etiqueta. Cada una deja una huella distinta y hay una pregunta por cada una.
- **Trabajo relacionado.** Los detectores vienen de tres tradiciones, el umbral depende de la escala y de las probabilidades a priori, F1 premia responder siempre positivo, y quienes estrecharon la definición de voz agregaron información que estos detectores no tienen.
- **Método.** Tres grupos de clips por las dos etiquetas, AUROC entre voz en vivo y fondo, BA en tres umbrales, intervalos por segmento. Un corpus de una casa con TV y ocho detectores con lo que da cada uno.
- **Resultados.** Los etiquetadores oyen la voz en vivo, el umbral de 0.5 está corrido para tres detectores y se corrige con otras grabaciones de la casa, y los errores restantes son TV que ningún umbral separa de la voz en vivo.
- **Conclusión.** Tres respuestas, tres controles con su momento y sus límites.

## Conteo

Salida de `scripts/control_tex.py` (`tools/salida/control_tex_v1.txt`).

```
Resumen: 180 palabras
    10  ranking
     7  decision rule
    14  definition
     8  live-speech label
     6  live-or-TV label
     7  live-speech clips
    13  TV-only clips
    13  background clips
    15  best threshold
     3  transferred threshold
     8  default threshold
Ningún término prohibido en el cuerpo
```

Prohibidos controlados: CMF, CMFV, chunk, chunks, scenario, criterion, oracle, optimal threshold, AUC, ROC-AUC, VAD model, non-speech clips, vocal content, system, systems, ASR, target, discrimination, separability, standard threshold, cross-validated. Además se buscó con `grep` en el texto plano del cuerpo punto y coma, guiones largos y dos puntos. Un primer `grep` sobre el `.tex` no vio los dos puntos de «Code and per-clip decisions» porque filtraba las líneas con `\cite`. El segundo, sobre el texto plano, no encuentra ninguno. Las 17 entradas de `refs.bib` se citan en el cuerpo.

## Páginas

`scripts/paginas_pdf.py` no se pudo correr porque no hay PDF. `tools/estimar_paginas.py` estima el cuerpo con la geometría de la plantilla de ICASSP y dos supuestos de letra (`tools/salida/paginas_estimadas_v1.txt`).

| Supuesto | Cuerpo | Margen |
| --- | --- | --- |
| 9 pt, 60 líneas de 60 caracteres por columna | 3.60 páginas | Entra con unas 40 líneas libres |
| 10 pt, 54 líneas de 54 caracteres por columna | 4.33 páginas | Se pasa unas 36 líneas |

Ya se aplicó el orden de recorte de la skill hasta el punto 5 (dos números fuera, una rama lateral acortada, dos repeticiones borradas, Datos y Detectores unidos en una subsección, la figura de 2.25 a 1.95 pulgadas). Si al compilar se pasa, lo siguiente es la prueba de borrar palabras frase por frase, y si no alcanza hay que preguntarle a Gabriel qué sale (candidatos en orden, la frase de Dinkel, la frase de Whisper small y la de Mallidi).
