# Ejemplo de lenguaje del área, el v4 de la prueba

El 28 de octubre de 2026 Gabriel leyó el v4 de la prueba desde cero, el primero que se seguía como una línea, y dijo «no tiene lenguaje científico suficientemente bueno». El v4 decía casi todo con verbos y nombres de todos los días, donde el área tiene un término y un predicado precisos. Esto pasó porque la sesión eligió para las partes nombres que se entendieran sin definirlos («threshold», «TV speech») y porque la historia en cinco oraciones, escrita en palabras comunes, le pasó su registro al artículo.

Cada par muestra una oración del v4 y cómo la escribiría un artículo del área. Las segundas versiones ilustran el registro. No son texto para copiar, porque cada artículo tiene que encontrar el suyo, y el contenido de la prueba está fijo.

## Predicados de todos los días

1. «… no off-the-shelf speech detector beats by more than 0.055 the F1 of answering "speech" to every clip.»
   - **El área.** «… no off-the-shelf speech detector exceeds the F1 of the all-positive baseline by more than 0.055.»
   - **Qué cambia.** «Beats» pasa a «exceeds», y «answering "speech" to every clip» al nombre que el área le da a ese clasificador.
2. «This figure does not say whether the detectors miss speech, use a misplaced threshold or respond to television (TV) speech.»
   - **El área.** «This metric conflates three sources of error, insufficient discriminability, a miscalibrated decision threshold and responses to broadcast speech that the target definition excludes.»
3. «An F1 at one threshold under one label mixes the three. An AUROC leaves out the threshold but, with TV counted as negative, still mixes the first and the third.»
   - **El área.** «A threshold-dependent metric under a single target definition conflates all three. AUROC is threshold-independent but, when TV is labelled negative, still confounds discriminability with the response to broadcast speech.»
4. «CHiME-Home lets the three causes be measured apart, because its annotation marks live speech and TV as separate sources.»
   - **El área.** «Because CHiME-Home annotates live speech and TV as separate sources, the three sources of error can be isolated.»
5. «… how well a detector's scores rank the first above the second does not depend on how TV is counted.»
   - **El área.** «… AUROC between these two groups is invariant to how TV is labelled.»

## Nombres descriptivos donde hay un término

6. «… or do they carry little evidence of live speech in this home?»
   - **El área.** «… or do they lack discriminative information about live speech in this domain?»
7. «Or the scores may rise with TV speech that the label counts as negative, which only information about the source of the speech can fix.»
   - **El área.** «Alternatively, the detectors may respond to broadcast speech that the target definition labels negative, an error that only source information can resolve.»
8. «The default threshold costs two of them 18 and 19 points of balanced accuracy against the best threshold …»
   - **El área.** «At the default threshold, two of them lose 18 and 19 points of balanced accuracy relative to the oracle threshold …»
9. Las partes «ranking», «threshold» y «TV speech».
   - **El área.** Las nombraría por el concepto, por ejemplo discriminabilidad, calibración del umbral de decisión y definición del objetivo. Así el lector reconoce en cada parte una idea que ya tiene de la literatura (teoría de detección de señales, prevalencia, protocolo de anotación).

## Lo que no es

El lenguaje del área no es jerga ni oscuridad. «Task LoRAs» era una etiqueta de una comunidad chica que Gabriel no entendía. «All-positive baseline», «threshold-independent» o «oracle threshold» son términos que cualquier lector de ICASSP conoce y que dicen en dos palabras lo que el v4 decía en ocho. Tampoco reemplaza a la línea. Un texto preciso que no se sigue sigue sin servir, y por eso esta pasada va después de la de la línea.
