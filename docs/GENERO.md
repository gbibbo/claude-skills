# El género de ICASSP, resumen e introducción

Escrito el 29 de octubre de 2026 antes del primer borrador, leyendo los resúmenes y las introducciones de la mitad del corpus que es para aprender el género (`corpus_genero/textos.md`, 24 artículos aceptados en ICASSP o en sus talleres, de 2020 a 2026). La mitad del jurado no se leyó. Se parte de `referencias/genero_icassp.md` de la skill, y acá va lo que esta mitad agrega o matiza.

## Cómo abre el resumen

- En 20 de los 24 resúmenes la primera oración sitúa el área o plantea el problema. Los otros cuatro abren con lo que hace el artículo, y tres de ellos son informes de un desafío o de un sistema («This paper summarizes the JHU team's efforts…», «This paper introduces the NWPU Team's entry…»). Ninguno abre con un resultado ni con una cifra de resultado.
- La primera oración nombra la tarea o la técnica con su término y dice de ella algo que el resto del resumen va a necesitar, una propiedad, una exigencia o un hueco.
  - «Keyword spotting (KWS) is a core human-machine-interaction front-end task for most modern intelligent assistants.»
  - «Diarization partitions an audio stream into segments based on the voices of the speakers.»
  - «Although acoustic scenes and events include many related tasks, their combined detection and classification have been scarcely investigated.»
  - «Large Audio Language Models (LALMs) have emerged as powerful tools for speech-related tasks but remain underexplored for fine-tuning, especially with limited speech data.»
  - «In TV services, dialogue level personalization is key to meeting user preferences and needs.»
- La segunda oración suele traer la limitación con «However», «Still», «While» o «Although», y la tercera o la cuarta lo que hace el artículo, muchas veces abierta por su necesidad («To bridge this gap, we…», «To systematically evaluate these issues, we…», «To this end we propose…»).

## Qué sigue en el resumen

- Lo que hace el artículo entra en la primera oración en 4 resúmenes, en la segunda en 5, en la tercera en 7, en la cuarta en 6 y más tarde en 2. En 16 de 24 entra a más tardar en la tercera.
- Los resúmenes de análisis o evaluación, los más cercanos a este artículo, dicen los hallazgos con verbos de evidencia y sin cifras («We show that although performance is overall improved, the filterbanks exhibit strong sensitivity to their initialisation strategy», «Our experimental results reveal limitations in these fundamental tasks»). Cuando hay una cifra, es la que resume el hallazgo y lleva su referente («with F1-scores dropping below 60% when music is in the background or has a short duration»).
- Los que llevan cuatro o más cifras son informes de desafío o de sistema, que listan puestos y puntajes.
- El cierre dice lo que el hallazgo implica para el área («These results highlight speech masking and short music length as critical open challenges…», «The limited movement from initialised values suggests that alternate optimisation strategies may allow…») o dónde están el código y los datos. Ninguno cierra con un imperativo.

## Cómo abre y cómo termina la introducción

- La primera oración define la tarea o sitúa el área. Cita en la primera oración en 10 de los 24 y dentro del primer párrafo en casi todos.
  - «Far-field automatic speech recognition (ASR) and speaker diarization are important areas of research and have many real-world applications such as transcribing meetings [1, 2, 3, 4] and in-home conversations [5].»
  - «Large audio-language models (LALMs) [1, …, 19] extend the capabilities of traditional text-based large language models (LLMs) by incorporating audio perception.»
  - «Speech tasks utilising deep learning typically use a fixed time-frequency representation of the audio signal, most commonly a spectrogram obtained through the short-time Fourier transform.»
- El primer párrafo dice con qué se hace hoy la tarea, con citas. El segundo o el tercero trae la limitación, casi siempre con «However».
- El modelo de forma más cercano es el de «Learnable Frontends that do not Learn» (2302.10014). Parte de un hallazgo que otros trabajos informaron («a recurring finding reported independently in learnable filterbank studies [5, 6, 7, 8] is that…»), presenta la lectura tentadora («It is tempting to say that…»), dice por qué no alcanza («While this may be true for some tasks, it does not explain…») y recién entonces plantea su pregunta («we seek to answer the following question…»). Este artículo tiene la misma forma, un resultado publicado cuya lectura obvia no se sigue de la cifra.
- Cómo terminan, contado a mano sobre los 24. Unas ocho con una lista de aportes, siete con los resultados adelantados en palabras, tres con el párrafo de organización del artículo y dos con una pregunta de investigación explícita.
- Las introducciones definen sin pedir permiso los términos que inventan («a variation we call batched data augmentation», «dubbed WASE») y no definen los del área (F1, AUROC, VAD, AudioSet).

## Rasgos medidos

`python -I <skill>/scripts/jurado.py rasgos --corpus corpus_genero --candidatos jurado/v7.json`, sobre el texto final del v7. Ningún rasgo cae fuera del intervalo del 5 al 95 % de los 24 publicados.

| Rasgo | v7 | Mediana publicada | Del 5 al 95 % |
| --- | --- | --- | --- |
| Cifras en el resumen | 3 | 0 | de 0 a 8,7 |
| Fracción de oraciones con cifra | 0,38 | 0 | de 0 a 0,55 |
| Cifras en la primera oración | 0 | 0 | de 0 a 1 |
| Palabras de la primera oración | 17 | 19,5 | de 13 a 33,6 |
| Oración donde entra «we» | 4 | 3 | de 1 a 4,85 |
| Palabras por oración | 21,6 | 21,4 | de 15,9 a 31,0 |

Dos rasgos quedan cerca del borde. La fracción de oraciones con cifra (0,38 contra un tope de 0,55) es la consecuencia buscada de dar un valor por parte, explicada abajo. «We» entra en la cuarta oración, porque antes van el contexto, el resultado publicado y lo que ese resultado mezcla, y esa es la forma de los resúmenes del corpus que parten de un problema ajeno, como el de 2602.06823, donde «we» entra en la cuarta oración después de «Broadcast audio, however, poses a different challenge…».

## Lo que este artículo hace distinto y por qué

- **La introducción termina con tres preguntas de investigación rotuladas y no adelanta resultados.** Gabriel lo pidió el 26 de octubre (`lo_aprendido.md`, «Introducción»), y en este corpus solo dos de 24 plantean una pregunta explícita. Lo que se encontró va en el resumen.
- **No hay lista de aportes con viñetas ni párrafo de organización.** Las preguntas cumplen esa función y ocupan menos en dos columnas (`lo_aprendido.md`, «Qué se descartó»).
- **El resumen lleva tres cifras y no una.** El hallazgo central es que tres medidas separan lo que una sola mezcla, y cada parte necesita su valor para que el lector la crea. Quedan las que dicen el hallazgo de cada parte (0,93, 19 y 0,71), cada una con su referente, y ninguna que el lector tenga que comparar con otra.
- **El cierre del resumen es una implicación que otro investigador puede aplicar, no un imperativo.** Gabriel pidió el 27 de octubre que la conclusión sea una instrucción que otro investigador pueda seguir (`lo_aprendido.md`, «Resumen», punto 9). Ninguno de los 24 resúmenes del corpus cierra con un imperativo, y los jueces de la validación castigaron «an unexplained imperative». El v7 lo resuelve diciendo qué necesita un detector que se ve así («may thus need a new threshold and speech-source information rather than replacement»), que es aplicable y tiene la forma del género.
