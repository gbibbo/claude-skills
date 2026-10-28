# Esquema del v5, una frase por párrafo

Escrito el 28 de octubre de 2026 antes de redactar, a partir del comentario de Gabriel sobre el v4 («No tiene lenguaje científico suficientemente bueno», `docs/COMENTARIOS_GB_v4.md`) y de la pasada 0 de `docs/LECTURA_v5.md`, que lee el PDF del v4 con esa pregunta. El v4 queda intacto. El contenido es el mismo (datos, cifras, tabla, figura y citas). El orden de los párrafos es el del v4, que se leía como una línea. Cambian el glosario, los nombres de las partes, el título y cada oración, que se reescribió desde el glosario y no desde el texto del v4.

## La historia en cinco oraciones

Escrita sin mirar el v4, en palabras comunes, para probar la idea. El artículo no hereda este registro (ver «El vocabulario del área»).

1. **El problema.** En un benchmark público grabado en una casa, ningún detector de voz listo para usar supera por más de 0,055 el F1 de decir «voz» a todo, cuente o no la televisión como voz.
2. **Por qué le importa a un colega.** Esa cifra no dice si el detector no distingue la voz del resto, si su umbral está mal puesto o si responde a la voz de la TV que la etiqueta excluye, y cada causa pide otro remedio.
3. **Qué se hizo.** Se reanalizan las decisiones por fragmento del benchmark, usando que el corpus anota aparte la voz en vivo y la TV para aislar cada causa.
4. **Qué se encontró.** Los etiquetadores de AudioSet distinguen bien la voz en vivo del fondo, el umbral por defecto les cuesta hasta 19 puntos a dos de ellos y un umbral elegido en otras sesiones lo recupera, y lo que queda son fragmentos con TV que ningún detector separa de la voz en vivo.
5. **Qué cambia para quien lo lea.** Un F1 bajo en una casa no prueba que el detector no tenga información sobre la voz. Antes de comparar detectores hay que medir la discriminación en fragmentos cuya etiqueta no depende de cómo se trate la TV, y contar aparte los errores en los otros.

**Leída como un colega del área.** El problema y la pregunta se entienden. Lo que no sabía es que, para los etiquetadores, el F1 bajo es casi todo umbral y TV, y la quinta le da un control aplicable a otro corpus. La historia es la del v4 y se sostiene.

## El vocabulario del área

Para cada concepto, el término que usa la literatura de detección y de clasificación de audio que el artículo cita o que un lector de ICASSP conoce. La fuente dice de dónde lo reconoce ese lector. Ninguno es jerga de una comunidad chica.

| Concepto | Cómo lo decía el v4 | Término del v5 | De dónde lo reconoce el lector |
| --- | --- | --- | --- |
| Parte 1. Que los puntajes separen los fragmentos con voz de los que no la tienen, medido con AUROC | ranking, rank above, carry evidence of | **discrimination**, discriminate, discriminative information | Teoría de detección de señales y evaluación de clasificadores (discriminación contra calibración, análisis ROC) |
| Parte 2. Que el umbral de decisión coincida con la escala de los puntajes | threshold, misplaced threshold | **threshold calibration**, miscalibrated threshold | Verificación de hablante y detección de palabras clave, donde calibrar el umbral es un paso propio |
| Parte 3. Qué fuentes de voz cuenta como positivas la etiqueta | TV speech | **target definition** | Detección con clase objetivo y no objetivo (verificación de hablante, el «target speaker» de Personal VAD) |
| Responder «speech» a todo fragmento | answering "speech" to every clip | **all-positive baseline** | Lipton et al. y la evaluación con F1 |
| El umbral que maximiza BA en los mismos fragmentos | best threshold | **oracle threshold** | Umbral u operación oráculo, habitual en ICASSP y DCASE |
| El umbral elegido en las otras seis sesiones | transferred threshold | **cross-validated threshold**, por validación cruzada dejando una sesión afuera (leave-one-session-out) | Protocolo estándar de validación cruzada |
| Las dos convenciones del benchmark | two conventions, counting TV as positive | **two target definitions**, con sus nombres de siempre, *live-speech label* y *live-or-TV label* | Ídem parte 3 |
| Proporción de fragmentos que el detector marca como voz | share of clips answered "speech" | **positive rate** | Estándar |
| Máximo sobre los cuadros | pooled by their maximum | **max-pooled**, pooling rule | Detección de eventos y etiquetado (PANNs, decision-level max pooling) |
| Etiqueta por fragmento de 4 s | labels mark sources per 4-s clip | **weak (clip-level) labels** | AudioSet, Hershey et al., DCASE |
| Intervalo por segmentos | bootstrap resamples of the 58 segments | **cluster bootstrap** over the 58 segments | Estadística |
| Las dos elecciones del pipeline | rescaling, two choices that change the scale | **score transformations** | Estándar |
| Detectores con puntaje y sin él | detectors that output a score, that output decisions | **score-based detectors**, **decision-only detectors** | Transparente, definido en 3.3 |
| Predicados | beats, mixes, leaves out, measure apart, does not say, carry, costs, fix, told apart, answer "no speech" | exceeds, conflates, is threshold-independent, isolate, does not identify, contain, lose relative to, resolve, disentangle, miss | Registro de cualquier artículo de ICASSP |

## Las partes

Las mismas tres causas del v4 en el mismo orden, nombradas por el concepto y no por el objeto medido.

| Parte | Mecanismo | Huella de un error | Pregunta | Prueba | Subsección |
| --- | --- | --- | --- | --- | --- |
| Discrimination | El puntaje del fragmento separa los fragmentos con voz de los que no la tienen | AUROC bajo entre fragmentos de voz en vivo y de fondo, cuya etiqueta no depende de la definición del objetivo | RQ1 | AUROC entre voz en vivo y fondo, con intervalo por bootstrap de conglomerados | 4.1 Discrimination (RQ1) |
| Threshold calibration | El puntaje contra el umbral da la decisión | BA en el umbral por defecto muy por debajo de la BA en el umbral oráculo, con AUROC alto | RQ2 | BA en 0,5, en el umbral oráculo y en el umbral por validación cruzada | 4.2 Threshold calibration (RQ2) |
| Target definition | La etiqueta de voz en vivo cuenta la voz de la TV como negativa y los puntajes responden a la voz de cualquier fuente | Falsas alarmas concentradas en los fragmentos solo TV y AUROC bajo entre voz en vivo y solo TV | RQ3 | Tasa de positivos por grupo, composición de las falsas alarmas y AUROC entre voz en vivo y solo TV | 4.3 Target definition (RQ3) |

## A quién sigue la línea

Igual que en el v4. Los ocho detectores entran en RQ1, los tres que solo dan decisiones salen ahí, RQ2 sigue a los cinco con puntaje y RQ3 a los cuatro etiquetadores, con el AUROC entre voz en vivo y solo TV de los ocho.

## Convenciones dichas una sola vez

Las del v4. BA, falsas alarmas y el umbral oráculo se refieren a la etiqueta de voz en vivo salvo que se diga otra cosa (método). Las transformaciones del pipeline se cuentan una vez, en 3.3, y en resultados aparecen solo donde explican un número.

## Párrafos

El orden y las bisagras son los del v4 (`docs/ESQUEMA_v4.md`). Cambia cómo se dice cada afirmación.

| Lugar | Qué afirma, en una oración y con los términos del v5 | Bisagra con lo anterior |
| --- | --- | --- |
| Resumen | En una casa parte de la voz es de la TV, y ningún detector supera por más de 0,055 el F1 de la línea de base que marca todo como positivo, cifra que no identifica la fuente del error. Se reanalizan las decisiones con la anotación separada. Los etiquetadores discriminan bien, el umbral por defecto les cuesta 18 y 19 puntos a dos de ellos (a uno por una transformación del pipeline) y la validación cruzada lo recupera, y lo que queda son fragmentos solo TV que ningún detector discrimina de la voz en vivo. Control final | Abre |
| Intro 1 | Los detectores listos para usar, la TV en una casa, el benchmark y la observación con la línea de base | Abre con el objeto y la observación |
| Intro 2 | La cifra no identifica cuál de tres fuentes de error actúa, cada una con su remedio y su nombre (discrimination, threshold calibration, target definition), y ni el F1 ni el AUROC con una sola definición del objetivo las separan | La observación pide la pregunta |
| Intro 3 | Como el corpus anota aparte la voz en vivo y la TV, sus tres grupos aíslan cada fuente | Responde cómo separar las fuentes |
| RQ1 a RQ3 | Una pregunta por fuente | Salen del párrafo anterior |
| Trabajo relacionado, RQ1 | La discriminación de estos detectores en audio doméstico se conoce solo indirectamente | Primera parte |
| Trabajo relacionado, RQ2 | Un cambio de priors mueve el umbral (Saerens). Lo nuestro elige el umbral en otras sesiones. El umbral por defecto (Silero) y el umbral de mejor F1 que eligió el benchmark (Lipton) | Segunda parte |
| Trabajo relacionado, RQ3 | Responder solo a parte de la voz pide un modelo o información adicional (Ding, Mallidi, Papayiannis). Ninguno evalúa detectores listos para usar con la anotación separada | Tercera parte, y cierra con lo que nadie hizo |
| Método, abordaje | Las medidas en el orden de las preguntas, la convención, el bootstrap de conglomerados y que el análisis es exploratorio | Abre el método desde las preguntas |
| Método, datos | El corpus, las sesiones y los segmentos, las dos etiquetas y los tres grupos | Lo que el abordaje usa |
| Método, detectores | Qué produce cada uno, max-pooling, el AUROC con 21 umbrales, detectores con puntaje y con decisiones | Sobre qué se mide |
| Método, pipeline | Dos transformaciones de los puntajes en Silero VAD y AST | Lo que el lector necesita para dos filas de la tabla |
| Resultados RQ1, 1 | Si faltara información discriminativa no se separarían voz en vivo y fondo. Los etiquetadores discriminan, Silero VAD menos y subestimado, los otros tres poco | La huella de la parte |
| Resultados RQ1, 2 | Los modos de falla de los tres detectores con decisiones | Cambio de sujeto anunciado |
| Resultados RQ1, 3 | Respuesta a RQ1 y a quién sigue RQ2 | Cierre |
| Resultados RQ2, 1 | La pérdida en 0,5 de cada detector con puntaje | La huella de la parte |
| Resultados RQ2, 2 | Por qué pierden Silero VAD y AST (transformaciones) y E-PANNs (conjetura) | «The three losses have different causes» |
| Resultados RQ2, 3 | El umbral por validación cruzada recupera la pérdida | La pérdida tiene remedio |
| Resultados RQ2, 4 | Respuesta a RQ2 y la brecha de 72 a 75 contra 87 a 91 que viene de los solo TV | Puente a RQ3 |
| Resultados RQ3, 1 | Las falsas alarmas que quedan son fragmentos solo TV | La huella de la parte |
| Resultados RQ3, 2 | Ningún detector discrimina voz en vivo de solo TV con AUROC mayor que 0,71 | «Could a different threshold separate them?» |
| Resultados RQ3, 3 | Con la etiqueta de voz en vivo o TV los etiquetadores siguen sin marcar de 34 a 54 % de los solo TV (conjetura). Respuesta a RQ3 | La aplicación que acepta la voz de la TV |
| Conclusión 1 | La respuesta de conjunto y una respuesta por pregunta | Abre |
| Conclusión 2 | Dos controles | Salen de RQ1 y RQ3 |
| Conclusión 3 | Límites | |

## El esquema leído como una línea

Leído de corrido es el del v4, que ya se leía sin volver atrás. Lo nuevo es que el párrafo 2 de la introducción presenta los tres nombres de las partes al describir cada fuente de error. En el v4 los nombres aparecían recién en el rótulo de cada pregunta. Así el lector reconoce cada parte como un concepto que ya tiene antes de leer la pregunta que la usa.

## Cifras del cuerpo

Todas las del v4, que salen de `tools/salida/informe_partes.txt` y `tools/salida/informe_analisis.txt`. El v5 no agrega ni saca cifras.

## Glosario del v5

| Concepto | Término | Prohibidos en el cuerpo |
| --- | --- | --- |
| Parte 1 | discrimination, discriminate | ranking como nombre de la parte, rank above, carry evidence |
| Parte 2 | threshold calibration, miscalibrated | misplaced threshold |
| Parte 3 | target definition | TV speech como nombre de la parte |
| Responder «speech» a todo | all-positive baseline | answering "speech" to every clip |
| Umbral que maximiza BA en los fragmentos evaluados | oracle threshold | best threshold |
| Umbral elegido en las otras seis sesiones | cross-validated threshold | transferred threshold |
| Proporción marcada como voz | positive rate | share of clips |
| Máximo sobre cuadros | max-pooled, pooling rule | pooled by their maximum |
| Transformaciones del pipeline | score transformations | rescaling, rescaled |
| Subconjuntos | the taggers, score-based detectors, decision-only detectors | detectors with scores |
| Decisión de un detector | classifies as speech, misses | answers "speech", answers "no speech" |

## Lo que cambió en el esquema durante las pasadas

Ninguna pasada pidió reordenar párrafos. Cambiaron el glosario y el título.
- **Pasada 2.** Las tres fuentes de error se definen en paralelo («The first concerns discrimination. If …»), porque la aposición «threshold calibration, a decision threshold that does not match…» le ponía al concepto el nombre de su falla.
- **Pasada 4.** El glosario suma las cantidades con que el área lee cada cifra, que faltaban porque el glosario se armó desde los nombres del v4 y no desde las medidas.

| Concepto | Término | Prohibidos en el cuerpo |
| --- | --- | --- |
| Proporción de positivos en los fragmentos con voz en vivo | hit rate | share of live-speech clips classified as speech |
| Proporción de positivos en fragmentos negativos | false-alarm rate | share of background clips classified as speech |
| Proporción de la clase positiva | prevalence | % of the clips are positive |
| Errores que quedan en el umbral oráculo | residual errors, residual false alarms | remaining |

- **Pasada 5.** El título pasa a «Error Sources of Off-the-Shelf Speech Detectors in Domestic Audio». Nombra la pregunta con el término del área y entra en una línea. La TV queda para la primera oración del resumen.
- **Lectura de control.** «Source» quedó reservado para la fuente de la voz (en vivo o TV) y «source of error» para las partes. El recorte había dejado «the candidate sources» y «one research question per source», y la intro 3 decía «as separate sources» y «the three sources of error» en la misma oración.
