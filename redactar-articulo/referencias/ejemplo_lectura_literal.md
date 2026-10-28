# Ejemplo de lectura literal, el comienzo del v2 de la prueba

El 28 de octubre de 2026 Gabriel leyó el v2 de la prueba desde cero y dijo «mirá cómo empieza. Tomate en serio cada frase que está escrita y verás que la reacción natural es "what the fuck is this shit?"». El v2 ya cumplía las reglas de estructura y de registro, y pasaba los contadores. Pero leídas al pie de la letra por un experto, casi todas las oraciones del comienzo son falsas, vacías, obvias o imposibles de entender en el lugar donde aparecen. El contenido de la prueba está fijo, así que lo que falla acá es la prosa. Cada entrada dice qué afirma la oración si se la toma en serio y qué regla de la skill la produjo.

## Resumen

1. «In domestic recordings, part of the speech comes from a television (TV).»
   - **Al pie de la letra.** Afirma algo de todas las grabaciones domésticas, y es falso para las que no tienen televisión. Además no dice de qué trata el artículo, porque no nombra la detección. El lector se pregunta quién dijo lo contrario.
   - **Qué la produjo.** La regla de abrir con un contexto liviano, cumplida con un dato que solo necesita la tercera parte.
2. «On the CHiME-Home recordings of a family lounge, when TV counts as speech, no off-the-shelf detector exceeds the F1 of always answering "speech", so aggregate scores hide whether errors arise in the ranking of clips, the threshold or the label's definition of speech.»
   - **Al pie de la letra.** «When TV counts as speech» usa una convención de etiquetado que todavía no se presentó. «No off-the-shelf detector» habla de todos los detectores que existen, cuando se probaron ocho que todavía no se nombraron. Que nadie supere el F1 de responder siempre «speech» cuando el 94,5 % es positivo es una propiedad conocida del F1, no un hallazgo sobre detectores. El «so» no se sigue. Al final caen tres nociones sin definir («ranking of clips», «the threshold», «the label's definition»).
   - **Qué la produjo.** Meter en una oración el problema, el hueco y las tres partes, para cumplir el plan del resumen en pocas palabras.
3. «We reanalyse a public benchmark's stored decisions for two voice activity detectors, two Whisper recognisers and four AudioSet taggers on 1946 clips labelled separately for live speech and for TV.»
   - **Al pie de la letra.** No dice por qué un reconocedor de habla es un detector de voz. «Stored decisions» es un detalle de implementación que el lector lee como que nadie corrió los detectores.
4. «The taggers separate live speech from other household sounds with an AUROC of up to 0.985.»
   - **Al pie de la letra.** La televisión también es un sonido de la casa, y justamente no la separan. «Other household sounds» es falso tal como está escrito, porque quiere decir solo los clips de fondo. «Up to» informa el mejor de cuatro.
5. «Three detectors lose 12 to 19 points of balanced accuracy at the default threshold of 0.5, two through output rescaling in the benchmark pipeline, and a threshold transferred from other sessions of the home recovers the loss.»
   - **Al pie de la letra.** Pierden contra qué (el mejor umbral) no se dice. Tampoco se dice cuáles son los tres detectores. La cláusula del medio anuncia en el resumen que el pipeline evaluado cambia la escala de los puntajes, sin decir por qué eso importa para la pregunta.
6. «The taggers' remaining false alarms are nearly all TV clips, which no detector separates from live speech with an AUROC above 0.71.»
   - **Al pie de la letra.** No se dice después de qué quedan esas falsas alarmas. Un AUROC de 0,71 no es separar, así que la oración se contradice.
7. «Before comparing detectors on domestic audio, set thresholds on held-out sessions and report TV clips separately.»
   - **Al pie de la letra.** Elegir umbrales en datos separados es práctica de manual. Decírselo a un lector de ICASSP como conclusión es tratarlo de principiante.
   - **Qué la produjo.** La regla de cerrar con una instrucción transferible, cumplida con la primera instrucción disponible aunque sea obvia.

## Introducción

8. «… and whether TV speech counts as speech depends on the application.»
   - **Al pie de la letra.** La voz de la televisión es voz, así que la oración es una tautología. Lo que depende de la aplicación es si cuenta como positivo.
9. «Off-the-shelf speech detectors come from three families, voice activity detectors (VADs), speech recognisers and taggers trained on AudioSet.»
   - **Al pie de la letra.** Es una taxonomía inventada y presentada como hecho. Un reconocedor de habla no es un detector de voz, y «entrenado en AudioSet» no define una familia.
10. «… 94.5% of the clips are positive when TV counts as speech, and the constant answer "speech" reaches an F1 of 0.972, which none of eight off-the-shelf detectors exceeds.»
    - **Al pie de la letra.** Usa otra vez la convención sin presentar. «The constant answer» es un nombre inventado para el clasificador trivial. Y presenta como primer dato del artículo algo que el lector sabe, que con esa prevalencia el F1 de decir siempre que sí es 2p/(1+p).
11. «With only live speech counted, the constant answer reaches 0.806 and the best detector 0.861.»
    - **Al pie de la letra.** Da dos cifras sin decir qué significa la diferencia.
12. «Such scores cannot tell whether a detector fails because its scores do not separate speech from household sounds, …»
    - **Al pie de la letra.** «Scores» nombra dos cosas en la misma oración, los valores de F1 y los puntajes de salida del detector. Y supone que los detectores fallan, cuando la oración anterior dice que el mejor supera al trivial.
13. «The three causes act at successive stages of a clip-level decision, and each leaves its own trace in the measures.»
    - **Al pie de la letra.** Es falso para la tercera causa. La etiqueta no es una etapa de la decisión del detector, es parte de la evaluación. «Leaves its own trace in the measures» es una metáfora y no una afirmación.
    - **Qué la produjo.** Copiar el armado de ERC-LM, donde los tres pasos sí son etapas del modelo.
14. «Finally, the answer is scored against a label …»
    - **Al pie de la letra.** «Finally» sigue la secuencia de etapas, como si evaluar fuera el último paso del detector.
15. «A poor ranking lowers AUROC and spreads errors over all kinds of clips.»
    - **Al pie de la letra.** La primera mitad es una tautología, porque el ordenamiento se definió como lo que mide el AUROC. La segunda no significa nada preciso, y un mal ordenamiento también puede concentrar los errores.
16. «A definition that the detector cannot follow concentrates errors on the clips whose label depends on it, and it changes AUROC between labels although the scores stay the same.»
    - **Al pie de la letra.** Un detector no sigue definiciones. Y que cambiar las etiquetas cambia el AUROC vale para cualquier métrica.
17. «A high AUROC places the failures in the decision rule or the definition, and a low one calls for a different detector.» (RQ1)
    - **Al pie de la letra.** Supone que hay fallas antes de medirlas. Un AUROC bajo también podría pedir otro pipeline, no otro detector.

## Lo que muestra

- Las oraciones se escribieron para cumplir reglas, no para decir algo verdadero.
  - Abrir con un contexto, y salió una verdad obvia y falsa en general (1).
  - Derivar las partes con su huella, y salió una secuencia de etapas que no existe (13).
  - Leer cada número, y salió una cifra trivial presentada como hallazgo (2, 10).
  - Cerrar con una instrucción, y salió una práctica de manual (7).
- Las palabras de ERC-LM («trace», «stages», «follow») tenían allí un referente preciso. Trasplantadas, quedan como metáforas.
- La lectura de control del v2 marcó registro y vueltas atrás, pero nunca preguntó si cada oración era cierta. Mi revisión del v2 tampoco lo hizo. Miró el contenido, que en esta prueba está fijo, y se le escaparon casi todas estas oraciones.
