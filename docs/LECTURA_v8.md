# Lectura del v8, título y aperturas

Hecha el 29 de octubre de 2026 sobre el texto plano que saca `jurado.py extraer` de `paper/paper_v8.tex`, de a un párrafo, como en el v7. No se compiló. Los comentarios de Gabriel son sobre una parte puntual (`docs/COMENTARIOS_GB_v7.md`), así que se repitió primero la pasada nueva «Las aperturas y el título» y después las demás, solo sobre lo que cambió y sus uniones con lo que quedó.

## Las aperturas y el título

Se escribieron al lado de las aperturas reales de `docs/GENERO.md` («Keyword spotting (KWS) is a core human-machine-interaction front-end task for most modern intelligent assistants», «Speaker diarization is the process of partitioning…»).

**La prueba en frío.** Seis subagentes Explore con opus, uno por versión, leyeron solo el título y las dos primeras oraciones del resumen y dijeron de qué trata el artículo, por qué importa y qué no entendieron. Cada uno recibió el texto en la consigna y no leyó archivos.

| Versión | Lo que entendió | Dónde se trabó | Qué se hizo |
| --- | --- | --- | --- |
| 1. «Voice-controlled devices in homes rely on speech detection to decide when the people present are speaking. A television (TV) in the room also produces speech, which these devices must not treat as a command.» | El tema y por qué importa | La primera le atribuye a la detección de voz algo que no hace, saber si el que habla está en la sala. La segunda mezcla la etapa de detección con la que decide qué es una orden, y es obvia | La primera pasa a nombrar la tarea y dónde importa, sin atribuirle nada |
| 2. «Voice activity detection (VAD) is a front end… In homes it faces household noise and television (TV) audio, whose speech voice-controlled devices must reject and other applications need not.» | El tema, y que la etiqueta depende de la aplicación | Un camino de jardín («whose speech voice-controlled devices») y un verbo elidido («need not»). El título «Fail» exagera, porque un detector que marca la voz de la TV hace su trabajo con una de las definiciones | Se reescribe la sintaxis y el título pasa a una pregunta |
| 3. Título «What Limits…?» y «There, a television (TV) adds speech that does not come from the people present, and a voice-controlled device must not respond to it.» | El tema y por qué importa | No dice cuál es la salida correcta del detector para la voz de la TV, que es justamente la definición del objetivo | La segunda oración dice la ambigüedad en voz alta |
| 4. «…so whether a detector should mark it as speech depends on the application.» | Todo, y predijo el artículo («score them under both conventions… break down their errors by cause») | «must ignore» seguido de «depends on the application» parece una contradicción | Se separa lo que hace el dispositivo de lo que hacen otras aplicaciones |
| 5. «…must ignore television (TV) speech, which other applications may label as speech, so its correct label depends on the application.» | Todo | «its» y «There» sin referente claro, el «so» como salto | Sale la cláusula del «so» por largo, y el referente queda explícito |
| 6. «A voice-controlled device must ignore television (TV) speech, which other applications may label as speech.» | Todo, y predijo que la mayor parte de las falsas alarmas vendría de la voz de la TV | La idea clave queda en una relativa | Pasa a una coordinada con «but», sin palabras de más |

Los seis lectores marcaron dos cosas que no se cambiaron. Una es que la primera oración es obvia para un experto. Es la función que tiene en el género y lo que Gabriel pidió, una introducción liviana. La otra es la objeción de que rechazar la voz de la TV es otra tarea y no un error del detector. El artículo la contesta en la cuarta oración y en la introducción, con la definición del objetivo como una de las tres causas, y va a la revisión.

**La introducción.** El primer párrafo nuevo dice qué es la detección de voz, en qué sistemas es la primera etapa, por qué una casa es difícil y qué exige un dispositivo que responde a órdenes, con las citas que hay. Los detectores listos para usar pasaron a abrir el segundo párrafo, que sigue con el benchmark.

**El título.** Tiene 11 palabras separadas por espacios, contra una mediana de 11 en ICASSP. Pregunta y no afirma, porque «Fail» exageraba (prueba en frío 2).

## La línea, lo que el lector tiene y cada oración en serio

| Lugar | Qué se vio | Por qué | Qué se hizo |
| --- | --- | --- | --- |
| Resumen, oración 4 | Al separar el contexto en dos oraciones, «we» pasó a la quinta, fuera de lo publicado según `rasgos` | La oración de lo que mezcla la métrica quedó entre el benchmark y lo que hacemos | Una sola oración, «Since this metric conflates…, we isolate the three…» |
| Resumen, oración 5 | «clips with neither live speech nor TV» | Largo | «clips without speech or TV», que es verdad, porque en CHiME-Home la TV es la única fuente de voz anotada aparte de las personas presentes |
| Resumen, oración 3 | «In one such home» perdió su referente cuando la segunda dejó de decir «in a home» | Referente | «In one home with a TV» |
| Intro 1 | «Speech recognition, speaker diarization and voice-controlled devices run it as a first stage» necesita una cita general que `refs.bib` no tiene | Falta la fuente | `\todo{cita general}` y PREGUNTAS 7 |
| Intro 1 | La glosa de CHiME-Home sostiene que en una casa la voz de las personas se superpone con sonidos domésticos y con la TV | | Se cita CHiME-Home ahí, y el segundo párrafo lo vuelve a glosar cuando presenta el benchmark |
| Intro 2 | «either as voice activity detectors (VADs)» repetía la sigla definida en el párrafo anterior | Dos presentaciones | «either as VADs» |
| Intro 4 y 5 | La introducción llegó a 759 palabras y el corte de 750 dejaba la RQ3 afuera | Largo | Salieron la cláusula «so that later processing is spent only on speech», la oración «Unlike F1, BA gives the all-positive baseline 50%…» y se acortó la del bootstrap. Quedó en 738 |

## Rasgos

`jurado.py rasgos` sobre `jurado/v8.json` sale con código 0. Cifras en el resumen 3, oraciones con cifra 0,38, cifras en la primera 0, palabras de la primera 15, «we» en la cuarta y 21,9 palabras por oración, todo dentro del 5 al 95 % de los 24 publicados.

## Imagen del problema

- **Resumen.** La detección de voz es la primera etapa de los dispositivos que responden a la voz, que tienen que ignorar la voz de la TV. Ocho detectores parecen no servir en una casa con TV, pero esa cifra mezcla tres causas, y medidas por separado los etiquetadores separan bien la voz en vivo, pierden por el umbral y se confunden con la voz de la TV.
- **Introducción.** La misma del v7, con el escenario armado antes de los detectores.
