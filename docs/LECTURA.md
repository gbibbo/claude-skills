# Lecturas del artículo, una pasada por pregunta

Cada pasada se hizo sobre el PDF compilado, de a un párrafo y sin mirar lo que sigue, como un lector del área que no conoce el trabajo. Las tablas y figuras se leen donde LaTeX las imprime. Para cada problema va por qué pasó y qué se hizo. La versión leída va en el título de cada pasada.

## Pasada 1, las aperturas y el título (v1)

El v1 compiló en cinco páginas, con el cuerpo hasta los dos tercios de la segunda columna de la página 4 y las referencias desde ahí. Se leyeron el título, el resumen y el primer párrafo de la introducción al lado de las primeras oraciones reales de `docs/GENERO.md`.

| Lugar | Qué sabe el lector ahora | Dónde se perdió | Por qué pasó | Qué se hace |
| --- | --- | --- | --- | --- |
| Título | Que se pregunta por qué fallan detectores de voz listos para usar en una casa con TV | Trece palabras, sobre la mediana de 11. «Fail» da por sentada una falla que el resumen tiene que mostrar | El título nombra el objeto y la pregunta, y la falla viene del benchmark | Se queda como pregunta, porque el hallazgo es distinto para los etiquetadores y para los demás y una afirmación corta tendría que elegir uno (PREGUNTAS 6). «Fail» se sostiene en la introducción con la cifra del benchmark |
| Resumen, 1 | Que en una casa un detector debe rechazar sonidos y, en ciertas aplicaciones, la voz de la TV | La inserción «and, for applications such as voice-controlled devices, the speech…» parte la lista de objetos y obliga a releer | Dos ideas encajadas en una oración, la exigencia general y la de una aplicación | Se separa la exigencia de la aplicación con una relativa al final («…the speech reproduced by a television (TV), which a voice-controlled device must ignore») |
| Resumen, 2 | Que la exactitud no distingue tres causas | «errors with different remedies» queda colgado como aposición | La aposición nombra a las tres causas sin verbo | «each calling for a different remedy» |
| Resumen, 3 | Qué se hizo, un reanálisis de ocho detectores en un corpus con anotación separada | Nada | | |
| Resumen, 4 | Que los etiquetadores discriminan, «unlike the voice activity detectors and Whisper models» | No se cree que Silero VAD discrimine mal, y el cuerpo dice que su 0,801 probablemente lo subestima | La oración agranda el resultado. Cotejada con el registro (R1.2), Silero VAD no entra en ninguna de las dos frases de la respuesta a RQ1 | «better than its voice activity detectors and Whisper models», que es verdad para los ocho valores y no afirma que los otros discriminen mal |
| Resumen, 5 | Que para dos etiquetadores el umbral está mal y otro lo arregla, de 56 a 74 % | ¿74 % es mucho o poco? | Falta el referente | Se resuelve en la oración siguiente, que se ubica «at the oracle threshold». Se mide en el PDF si cabe «close to the oracle threshold» |
| Resumen, 6 | Que casi todas las falsas alarmas caen en la TV | «At their best threshold» usa un término que el cuerpo prohíbe, y «their» no dice si son los dos etiquetadores de la oración anterior o los cuatro. «which their scores separate poorly from live speech» mezcla fragmentos y voz | Término fuera del glosario. Referente ambiguo. El relativo apunta a fragmentos y la comparación a voz | «At the oracle threshold, nearly all false alarms of the four taggers fall on clips with TV and no live speech, which their scores barely separate from live-speech clips» |
| Resumen, 7 | El remedio | Nada. Responde el título junto con 4 a 6 | | |
| Intro, 1 | En una casa la voz de las personas se superpone con sonidos y TV | Dice con otras palabras lo mismo que la primera oración del resumen (casa, sonidos de la casa, TV) | Las dos abren desde el escenario. La pasada pide que difieran (punto 6) | La introducción abre desde el papel de la tarea en los sistemas que la usan, con citas, y la dificultad de la casa pasa a la segunda oración |

**Las aperturas una al lado de la otra.** Resumen, «In homes, a speech detector receives household sounds and the speech reproduced by a television (TV), which a voice-controlled device must ignore.» Introducción, «Before a voice-controlled device interprets a command or a speech recogniser transcribes a conversation, a speech detector usually selects the audio that contains speech.» La primera sitúa desde el escenario y su exigencia, la segunda desde el papel de la tarea en los sistemas. No se repiten.

**Encabezados.** Introducción, trabajo relacionado, método (abordaje, datos y detectores), resultados por parte con su pregunta, conclusión. Son cortos y dicen de qué trata cada sección.

**En frío.** Un subagente sin contexto leyó solo el título y las dos primeras oraciones del resumen del v2. Lo que dijo y lo que se hizo va debajo.
