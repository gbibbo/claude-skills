# El género de ICASSP, resumen e introducción

Medido el 29 de octubre de 2026 sobre 49 artículos aceptados en ICASSP o en sus talleres, de 2019 a 2026, de las categorías eess.AS y cs.SD de arXiv, sobre detección de voz, eventos sonoros, etiquetado, audio doméstico, modelos de audio y lenguaje y diarización. Se eligieron al azar con semilla fija (`scripts/corpus_arxiv.py`). Los conteos de rasgos salen de `scripts/jurado.py rasgos`, las primeras oraciones se clasificaron a mano y los desvíos salen de los motivos de los jueces de la validación (`referencias/jurado.md`). Para otro lugar se rehace con su propio corpus y queda en `docs/GENERO.md` del proyecto.

Esto se lee antes de escribir el resumen y la introducción, para saber cómo escribe el lugar. No son reglas. Lo que dice Gabriel manda sobre lo que hace el corpus.

## Cómo abre el resumen

- En 38 de los 49 resúmenes la primera oración sitúa el área o plantea el problema. En los otros 11 abre con lo que hace el artículo («This paper…», «We present…»). Ninguno abre con un resultado, y ninguno trae una cifra de resultado en la primera oración.
- La primera oración tiene una mediana de 20 palabras (entre 15 y 29 en el 80 % central).
- Casi todas podrían abrir otro artículo del mismo tema, y esa es su función, poner al lector en el área. Lo que las separa de una verdad obvia es que nombran la tarea con su término y afirman algo preciso sobre ella.
  - «Keyword spotting (KWS) is a core human-machine-interaction front-end task for most modern intelligent assistants.»
  - «Diarization partitions an audio stream into segments based on the voices of the speakers.»
  - «Data augmentation is an inexpensive way to increase training data diversity and is commonly achieved via transformations of existing data.»
  - «Speech emotion recognition (SER) with audio-language models (ALMs) remains vulnerable to distribution shifts at test time, leading to performance degradation in out-of-domain scenarios.»
  - «Large audio-language models (LALMs) unify speech and text processing, but their robustness in noisy real-world settings remains underexplored.»
- Las aperturas que los jueces castigaron dentro del mismo corpus prometen sin decir («One fascinating aspect of…»), exageran («Transformer models rule the field») o anuncian vaguedades («Some studies have revealed…»).

## Qué sigue en el resumen

- Lo que hace el artículo («we», «this paper») entra en la primera oración en 11 resúmenes, en la segunda en 10, en la tercera en 13, en la cuarta en 8 y más tarde en 7. En 34 de 49 entra a más tardar en la tercera.
- La segunda oración sigue contextualizando, casi siempre con la limitación o la necesidad dicha en general. Ninguno de los 49 nombra en la segunda oración el resultado de un estudio concreto. Gabriel pidió lo mismo el 29 de octubre, cuando el v7 de la prueba usó la segunda oración para el benchmark.
- La mediana es una cifra por resumen, y en el 90 % hay tres o menos. La mediana de oraciones con alguna cifra es 0,12. Los resultados se dicen sobre todo con palabras del área («significantly outperforms», «shows a clear improvement», «achieves state-of-the-art performance»), y la cifra que queda es la principal.
- La oración típica tiene unas 21 palabras y una idea.

## Cómo abre y cómo termina la introducción

- La primera oración define la tarea o sitúa el área, casi siempre con una cita.
  - «Audio Tagging (AT) is the task of assigning one or multiple semantic labels to an audio clip.»
  - «Speaker diarization is the process of partitioning an input audio into segments that indicate "who spoke when".»
  - «Voice Activity Detection (VAD), also known as speech activity detection or speech detection, is a binary classification task of inferring which segments of…»
- El primer párrafo dice por qué la tarea importa y con qué trabajos se hace hoy, con citas. La introducción se toma su tiempo, y lo que hace el artículo entra en la oración 14 en la mediana (en la 7 en el cuarto más rápido). La del v7 de la prueba arrancaba con una afirmación técnica sobre los detectores, y Gabriel pidió empezar más suave. Después viene la limitación o lo que no se sabe, después lo que hace este artículo.
- Las cifras de los resultados no van al comienzo. Contado con una búsqueda de palabras, y por eso aproximado, en 29 de 49 los últimos párrafos adelantan los resultados en palabras, en 12 hay una lista de contribuciones y en 8 preguntas de investigación.
- La introducción cita aunque haya una sección de trabajo relacionado. El v7 de ERC-LM cita cinco trabajos en la suya, y Gabriel lo aprobó.

## Los desvíos de las versiones rechazadas de la prueba

Las seis versiones de la prueba desde cero (27 y 28 de octubre) se apartaban del género de modos que los jueces nombraron casi con las mismas palabras.

| Desvío | Cómo lo dijeron los jueces | Qué hace el corpus |
| --- | --- | --- |
| El resumen abre con un resultado y una cifra (v4, v6) | «begins with a dense negative statistic… before saying what task, data or question the paper addresses» | Abre con el área o el problema, sin cifras |
| La mitad de las oraciones del resumen lleva una cifra, con 4 a 6 por resumen | «piles up compressed clauses that the reader cannot interpret» | Una cifra por resumen, la principal |
| La introducción no cita a nadie | «cites no prior work at all», en casi todos los juicios | Cita desde la primera oración |
| La introducción abre con números del benchmark antes del porqué | «starts with numbers instead of a problem», «before it says why the problem matters» | El porqué y el estado del área van primero |
| Oraciones largas encadenadas con comas y aposiciones | «long chains of appositions joined by commas» | Una idea por oración, unas 21 palabras |
| Explica lo que el lector sabe (v1) | «explaining basics to ICASSP readers as if they were students», por «an F1 score, the harmonic mean of precision and recall» | Da por sabidas las métricas del área |
| Cierra el resumen con un imperativo suelto | «closes with an unexplained imperative» | Cierra con lo que el resultado implica, o con disponibilidad |

La causa común es una inferencia, todavía sin prueba aparte. Quien escribía nunca había visto un artículo real del lugar y aplicaba reglas pensadas para corregir otros defectos («ningún número suelto», «cada afirmación sostenida donde aparece», «la introducción no contiene el trabajo relacionado»), llevadas al extremo. La prueba es el v7 de la prueba, escrito desde cero con este género a mano.
