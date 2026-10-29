# Ejemplo trabajado. Las aperturas del v7 al v8 de la prueba desde cero

El 29 de octubre de 2026 Gabriel aprobó el v8 de la prueba desde cero («Bien! Mucho mejor. Aprobado :)»). Es el primer texto escrito desde cero con esta skill que aprobó. Del v1 al v6 los rechazó, y el v7 lo rechazó por sus aperturas. Este archivo muestra qué cambió y qué paso de la skill lo produjo. El artículo de prueba reanaliza un benchmark de detectores de voz en una casa con televisor, y su contenido estuvo fijo en todas las versiones.

## Lo que produjo el v7

Un escritor sin contexto, con la skill después de sumar el género del lugar y el jurado (paso 3 de «Antes de escribir» y sección 4). El jurado lo aprobó. El tono mejoró mucho respecto del v6, y Gabriel lo dijo.

> **Discriminability, Threshold Calibration and Target Definition as Causes of Error in Off-the-Shelf Speech Detection at Home**
>
> Whether a speech detector in a home should respond to television (TV) speech depends on its application. A public benchmark found that none of eight off-the-shelf detectors clearly exceeds the F1 of the all-positive baseline, with TV speech labelled either way.
>
> *Introducción.* Off-the-shelf models can detect speech without training on the target domain, either as voice activity detectors (VADs) [1, 2], through the regions that a speech recogniser transcribes [3], or through the speech classes of audio taggers trained on AudioSet [4–8]. In a home with a television (TV), these detectors also receive speech that does not come from the people present.

**Lo que dijo Gabriel.** La primera oración del resumen no se entiende entera. La segunda va directo a un benchmark, y ese no es el lugar para detalles de la literatura ni de un estudio que no es este, porque la segunda oración tiene que seguir contextualizando. La introducción empieza de lleno y tendría que tomarse tiempo para contextualizar. Después pidió reforzar las aperturas, porque son lo primero que ve el lector, y títulos más directos y cortos.

**Por qué pasó.**
- La primera oración abría con una subcuestión, si el detector debe responder a la TV, y daba por sabido el problema.
- El escritor armó el resumen hacia atrás desde el benchmark y usó su resultado como la limitación de la segunda oración. Ninguno de 49 resúmenes de ICASSP hace eso.
- La introducción salteó qué es la tarea y para qué sirve.
- El título nombraba las tres partes y llegó a 18 palabras, cuando la mediana de ICASSP es 11.
- El jurado juzgaba el texto entero, y un resto mejor que el de los publicados típicos tapó una apertura débil.

## Lo que produjo el v8

El mismo escritor, con la sección 6 («Con los comentarios de Gabriel») y la pasada nueva «Las aperturas y el título».

> **What Limits Off-the-Shelf Speech Detection in Homes with a Television?**
>
> Speech detection is the front end of many speech systems, including voice-controlled devices in homes. A voice-controlled device must ignore television (TV) speech, but other applications may label it as speech. In one home with a TV, a public benchmark found that none of eight off-the-shelf detectors, including four AudioSet taggers, clearly exceeds the F1 of the all-positive baseline.
>
> *Introducción.* Speech detection, also known as voice activity detection (VAD), decides which segments of an audio signal contain speech. Speech recognition, speaker diarization and voice-controlled devices run it as a first stage. Homes are a difficult setting, because the speech of the people present overlaps with household sounds and a television (TV) adds speech that does not come from them [1]. A device that responds to spoken commands must not treat TV speech as a command, a requirement addressed by speaker-conditioned VAD [2], device-directed speech detection [3] and media sound detection [4].

**Qué cambió.**
- La primera oración nombra la tarea y dice dónde importa. La segunda sigue en el contexto con la TV, y el benchmark baja a la tercera.
- La introducción empieza por qué es la tarea, en qué sistemas es la primera etapa y qué tiene de difícil una casa. Recién en el segundo párrafo llegan los detectores listos para usar y el benchmark.
- El título tiene 11 palabras y pregunta lo que el artículo contesta.
- El escritor probó las aperturas con lectores en frío. Dejó la versión en la que todos entendían de qué trataba el artículo y por qué importaba.

**El jurado.** En la prueba de aperturas, el v8 quedó segundo de cinco frente a aperturas publicadas en sus tres grupos, sin señalamientos. El v7 quedó último dos veces.

## Lo que Gabriel no objetó y queda para mejorar

La primera oración del v8 es correcta pero obvia para un experto, y el título pregunta en lugar de decir qué se encontró. Gabriel lo aprobó igual, así que es un margen de mejora y no un defecto.
