# Esquema del v2

Escrito el 28 de octubre de 2026 antes de redactar el v2, a partir del comentario de Gabriel sobre el v1 (`docs/COMENTARIOS_GB_v1.md`). Las partes, las preguntas, los resultados, las cifras, la tabla y la figura son los del v1 (`docs/ESQUEMA_v1.md`). Cambian el registro de cada oración y el lugar donde se cuenta el pipeline del benchmark.

## Qué cambia respecto del v1

- **Lector.** Un investigador de ICASSP. No se definen F1, AUROC, BA, umbral, VAD, AudioSet ni Whisper. Las siglas de métricas se expanden una vez y sin definición. Se definen solo las partes, las dos etiquetas y los tres grupos, que son del artículo.
- **Sin verdades obvias.** Cada oración afirma algo de este trabajo o prepara una afirmación de este trabajo.
- **Términos y números en lugar de palabras llanas.** «hear» sale entero, porque el artículo no lo define. «almost perfectly» pasa a la cifra.
- **Fuerza por el verbo.** Ninguna etiqueta entre paréntesis.
- **Sin oraciones del v7 de ERC-LM.** Tampoco los cierres «So, for RQx», que cada subsección reemplaza por su propia frase de respuesta.
- **Pipeline.** El artículo dice que reanaliza las decisiones guardadas de un benchmark público (cita como `\todo{}`, PREGUNTAS 1). La segunda logística de Silero VAD y el softmax de AST se cuentan una vez en el método (3.2), como propiedad de ese pipeline, con su efecto en la escala y en el ordenamiento. En resultados explican el número con una remisión a 3.2, y no se presentan como hallazgo sobre los detectores. El límite del v1 sobre el pipeline sale de la conclusión porque ya está en el método.
- **F1.** El párrafo de resultados «F1 would have hidden this step» se vuelve una frase del abordaje que justifica BA, porque la misma idea ya estaba en la introducción y en el trabajo relacionado.
- **Lo nuevo frente al benchmark.** El abordaje dice que el benchmark informó F1 en el mejor umbral y AUROC por etiqueta, y que los grupos, el umbral transferido y los intervalos por segmento son de este análisis.

## Párrafos

| Lugar | Qué afirma | Registro que cambia |
| --- | --- | --- |
| Resumen | TV como voz según la aplicación. F1 no supera la respuesta constante, así que no se sabe en qué paso nace el error. Qué se reanaliza. AUROC hasta 0.985. 12 a 19 puntos de BA en 0.5, dos por el pipeline, recuperados con el umbral transferido. Falsas alarmas de TV con AUROC de 0.71 como techo. Instrucción | Sin «must know», «almost perfectly», «sit too low or too high». El pipeline nombrado |
| Intro 1 | Qué recibe un detector en audio doméstico, las tres familias, el F1 de la respuesta constante y las tres causas posibles con su remedio | Sin definición de F1 ni «anyone who», «hear», «talks» |
| Intro 2 | Las tres causas actúan en tres etapas de la decisión y cada una deja su huella | Sin «passes through three steps» ni la interpretación probabilística de AUROC. BA se expande acá |
| Intro 3 y RQ | Las dos anotaciones de CHiME-Home vuelven legibles las huellas. AUROC entre voz en vivo y fondo no depende de la TV. Qué se reanaliza. Tres preguntas | Sin «The decisive control», «TV problem», «hearing problem» ni «This leads to…». BA sin definición dentro de RQ2 |
| Trabajo relacionado | Mismos trabajos y mismas afirmaciones verificadas del v1 | Sin «needs a score that rises…», «a small neural network», «text with timestamps», «10-s YouTube clips» ni «A score becomes a decision…» |
| Método, abordaje | Cada decisión por su necesidad, BA en lugar de F1 con el dato que lo justifica, qué es nuevo y que todo es exploratorio | Sin «The three questions dictate four choices» |
| Método, datos, detectores y pipeline | Corpus, etiquetas con sus cifras, detectores, cómo se guardaron las decisiones. Párrafo nuevo del pipeline | Párrafo nuevo |
| Resultados RQ1 | Igual que el v1 | Sin «almost perfectly», «(inference)», «(hypothesis)», «hear». Silero con su causa en el pipeline |
| Resultados RQ2 | Pérdida en 0.5, su causa (pipeline para Silero y AST, conjetura para E-PANNs), el umbral transferido y la respuesta | Sin «The cause is the scale of the scores» ni «(evidence)». Sin el párrafo de F1 |
| Resultados RQ3 | Igual que el v1 | Sin «Telling a person in the room from a loudspeaker» |
| Conclusión | Respuestas, controles y límites | RQ2 con el pipeline. Límite del pipeline fuera |

## Glosario del v2

El del v1 (`docs/ESQUEMA_v1.md`), con estos cambios.

| Concepto | Término | Prohibidos en el cuerpo |
| --- | --- | --- |
| Código del benchmark que corrió los detectores y guardó sus decisiones | benchmark pipeline, pipeline | wrapper |
| Respuesta «speech» de un detector | answers ``speech'' to | accept, reject |
| Palabras llanas que el v1 usaba | | hear, hears, heard, hearing, almost perfectly, loudspeaker, in the room, talks, anyone who |
| Glosas de lo que el lector sabe | | harmonic mean, chance level |
