# Lecturas del v1 en adelante

Hechas el 3 de noviembre de 2026 sobre el PDF compilado (imágenes de página del artefacto), de a un párrafo y sin mirar lo que sigue, como un lector de ICASSP que no conoce el trabajo. Las tablas y figuras se leen donde LaTeX las imprime. Cada pasada tiene su pregunta. Por el tope de seis compilaciones, varias pasadas se leyeron sobre el mismo PDF, en el orden de la skill, y sus cambios entraron juntos en la versión siguiente.

Compilaciones. La 1 (corrida 41666072959) falló por un `\input` dentro del `tabular`. La 2 (41666481701) dio el v1, en cuatro páginas con las referencias desde la cuarta.

## v1, pasada «Las aperturas y el título»

Leídas al lado de las aperturas de `docs/GENERO.md` («Keyword spotting (KWS) is a core…», «Diarization partitions…», «Audio Tagging (AT) is the task of…»).

| Lugar | Qué sabe el lector | Dónde se perdió | Por qué pasó | Qué se hace |
| --- | --- | --- | --- | --- |
| Título | Que se pregunta qué limita a detectores listos para usar en una casa con TV | En nada, pero tiene 12 palabras y dos artículos de más | Se escribió antes de ajustar | «What limits off-the-shelf speech detectors in a home with television?», 11 palabras |
| Resumen, 1 | Que hay detectores listos para usar que no piden datos etiquetados | No sabe de qué tarea ni de qué escenario habla, «target environment» no dice nada | La oración nombra los modelos antes que la tarea | Abre con la tarea y el escenario, «Speech detection in domestic audio can rely on…» |
| Resumen, 2 | Que la TV también produce voz | «whether it counts as speech» es una tautología al pie de la letra (la voz de la TV es voz) | Se escribió la idea y no lo que decide la aplicación | «whether a detector should respond to it depends on the application» |
| Resumen, 3 | Que un benchmark dio cifras casi triviales | «under either definition» no tiene referente, porque el resumen nunca dijo que hubiera dos definiciones. «without showing why» cuelga al final | Se comprimió el problema en una sola oración | Las dos definiciones se dicen como «whether or not TV audio was labelled as speech», y el «por qué» abre la oración siguiente |
| Resumen, 4 | Que se reanaliza | «live speech» y «TV clips» se usan después sin definir | La oración presenta la anotación sin decir qué es la voz en vivo | Se define «live speech» como la voz de las personas presentes |
| Resumen, 7 | Que quedan falsas alarmas en la TV | «Most remaining errors» es falso para los detectores que solo dan decisiones (en WebRTC VAD las falsas alarmas en TV son un 36 % de sus errores) y ambiguo de quién | El sujeto no se dijo | «Nearly all of the taggers' remaining false alarms fall on clips with TV audio and no live speech», que es lo que dicen los datos (99 a 100 %) |
| Resumen, 8 | Que esos detectores necesitarían otro umbral | La forma es casi la del cierre del v7 citado en `GENERO.md`, y la regla es tomar la forma y no las palabras | Se escribió de memoria | Cierra con la oración 5 de la historia, qué medida dice qué remedio necesita un detector |
| Resumen entero | | 191 palabras contra un tope de 170 | Cada oración arrastra una cláusula de más | Se recorta en la reescritura |
| Intro 1 | La tarea, sus tres clases de detectores con citas y la TV | Se lee suave. «may count it as speech» es un «may» vacío | Se quiso no inventar una aplicación | «while other applications need not ignore it», que es lo que dice el contenido |

## v1, pasada «La línea»

| Lugar | Qué sabe el lector ahora | Qué espera | Dónde se perdió | Por qué pasó | Qué se hace |
| --- | --- | --- | --- | --- | --- |
| Intro 2 | El benchmark, el F1 trivial, Lipton y tres causas con remedios | Cómo se separan | El párrafo hace dos cosas y es largo (media columna). «A detector can err for three reasons» clasifica sin derivar por qué son tres | La clasificación llegó antes que su derivación | Se parte en dos. El párrafo nuevo deriva las tres causas de los tres elementos de los que depende que una decisión sea un error (el puntaje, el umbral, la etiqueta), y recién después las nombra |
| Intro 3 | Los grupos y las huellas | Las preguntas | «A detector whose scores lack speech information thus ranks…» tiene un «thus» que no se sigue de la oración anterior. El último enunciado tiene «them» y «they» sin referente claro | La huella se escribió como consecuencia y no como medida | Cada huella se dice como una medida («The AUROC between live-speech and background clips therefore measures discriminability under either definition»), con el «therefore» que sí se sigue |
| RQ1 | La pregunta | | «A low AUROC would call for another detector» repite el remedio del párrafo 2 | Una idea en dos lugares | Sale. Las preguntas dicen qué se compara |
| Trab. rel., RQ1 | Lo que se sabe de los etiquetadores y de Whisper | | Dinkel queda sin decir qué le falta para RQ1 | Falta el paso 3 del párrafo de antecedentes | Se dice que evaluó un VAD entrenado y no los etiquetadores tal como vienen |
| Trab. rel., RQ3 | Tres trabajos con información sobre la fuente | | «RQ3 separates the two» es falso, la separación la hacen RQ1 y RQ3 juntas | Cierre escrito por simetría | «RQ1 and RQ3 separate the two» |
| Resultados 4.3, final | La respuesta | | «call for source information rather than a better detector» aparece igual en 4.3 y en la conclusión | Una idea en dos lugares | Sale de la respuesta de 4.3, que ya lo dijo dos oraciones antes |

**Imagen al final de cada sección.** Resumen, unos detectores casi triviales en una casa con TV, por tres causas separables. Introducción, una decisión es error por el puntaje, el umbral o la etiqueta, y la anotación de CHiME-Home permite medir cada uno donde actúa. Trabajo relacionado, nadie midió esto en detectores listos para usar. Método, qué da cada detector y qué cambia el pipeline. Resultados, los etiquetadores separan, el umbral cuesta en tres y se recupera, y lo que queda es la TV. Conclusión, tres respuestas y tres controles.

## v1, pasada «Lo que el lector tiene»

| Lugar | Qué falta | Qué se hace |
| --- | --- | --- |
| Resumen, 7 | «TV clips» no está definido en el resumen | «clips with TV audio and no live speech» |
| 4.2 | «the map to [0.50, 0.73]» pide recordar el método, dos secciones atrás | Glosa, «the logistic map to [0.50, 0.73] (Sec. 3.1)» |
| Tabla 1 | Se imprime arriba de la página 3, antes de 4.1. La leyenda define sus columnas, pero «†» no explica por qué las tres BA coinciden | La leyenda dice que un detector con un único punto de operación tiene la misma BA en los tres umbrales |
| Tabla 1, título | «The taggers … lose BA at the default threshold» es falso para PANNs y PaSST, que pierden menos de cinco puntos | Dice qué detectores pierden, E-PANNs, AST y Silero VAD |
| Método 3.1 | «Whisper tiny and Whisper small … count as speech every frame» hace a Whisper sujeto de una regla que es del pipeline | «every frame inside a region that the model transcribes counts as speech» |

## v1, pasada «Cada oración en serio» (lectura literal)

Se leyeron solas todas las oraciones del resumen y de la introducción, y las de los resultados que afirman algo.

- «barely better than labelling every clip as speech» sería falso, porque WebRTC VAD y los dos Whisper tienen un F1 por debajo del trivial. Se queda «none … clearly outperformed», que es cierto para los ocho.
- «while that ranking stays intact» es impreciso. Un umbral no cambia el AUROC, que no depende del umbral. Se dice así.
- «Separating live from TV speech requires source information» es más fuerte que lo que muestran los datos. Pasa a «calls for».
- «Silero VAD … stays at 50.0%» no dice el referente. Se agrega que es la BA del clasificador que dice voz siempre.
- «So, for RQ1, … separate live speech» no dice de qué. Se agrega «from background clips».
