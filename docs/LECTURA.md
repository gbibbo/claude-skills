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

## v2, pasada «Una idea, un lugar»

Compilación 3 (corrida 41667931254), cuatro páginas, referencias desde la cuarta. Se listaron las ideas del texto con cada lugar donde aparecen.

| Idea | Dónde aparece | Dónde queda y qué se hace |
| --- | --- | --- |
| El F1 del clasificador que dice voz siempre crece con la proporción de positivos | Intro 2 y otra vez como razón en 3.2 | Queda en la intro, que lo demuestra. En 3.2 pasa a una remisión, «unlike its F1 (Sec. 1)» |
| El umbral oráculo maximiza la BA en los mismos fragmentos | Se define en la intro 4 y se vuelve a justificar en 3.2 («no threshold reaches a higher BA on the same clips») | Queda la definición en la intro. 3.2 dice solo que es un techo que ningún sistema desplegado conoce |
| El umbral validado no usa etiquetas de la sesión evaluada | 3.2, y otra vez en 4.2 como frase de apertura | Queda en 3.2. 4.2 abre con lo que recupera |
| El umbral elegido en las otras sesiones, antes de tener nombre | Intro 5, RQ2, trabajo relacionado RQ2, 3.2 | Se nombra «cross-validated threshold» en la intro 5, y las demás menciones pasan a ser remisiones que agregan algo (qué pide, cómo se calcula) |
| Los valores de BA de la tabla | 4.2 repetía entre paréntesis 71,1, 71,9, 56,9, 74,9, 74,4 y 74,3 | Salen del texto. Quedan las pérdidas y las ganancias con su intervalo, que la tabla no tiene |
| La respuesta a RQ2 | «So, for RQ2» y la conclusión decían casi la misma oración | La de 4.2 pasa a decir qué muestra sobre el mecanismo (el umbral por defecto falla donde el pipeline o una salida por fragmento corre los puntajes). La conclusión resume |
| Las dos definiciones difieren solo en los fragmentos de TV | Intro 4 y final de 4.2 | En 4.2 es la premisa de una inferencia y queda como cláusula breve, que la regla de cada enunciado pide |
| Solo cuatro umbrales de Silero VAD caen en su rango | 3.1, 4.1 y 4.2 | Queda explicado en 3.1. En 4.1 y 4.2 entra solo como premisa breve de dos inferencias distintas (el área subestimada y el intervalo ancho) |

## v2, pasada «Cada enunciado se explica a sí mismo»

| Lugar | Enunciado | Qué le faltaba | Qué se hace |
| --- | --- | --- | --- |
| Intro 2 | «That baseline's F1 depends only on the share of positive clips» | El porqué | «has a recall of one and a precision equal to the share of positive clips, so its F1 is…» |
| Intro 2 | «an uninformative classifier maximises F1 by labelling every example positive [9]» | El porqué estaba en Lipton | Se escribe en la oración. Su precisión no cambia con lo que etiqueta y su recall crece con cada positivo |
| Intro 4 | «Responses to TV speech labelled negative … lower the AUROC between live-speech and TV clips» | Por qué baja ese AUROC | Primero se dice que la voz de la TV sube los puntajes de esos fragmentos hacia los de la voz en vivo |
| Trab. rel. RQ1 | mAP «which does not isolate speech» | Por qué no la aísla | «which averages speech with hundreds of other classes» |
| Trab. rel. RQ2 | «a threshold fixed in training can be misplaced in deployment» | La condición, que las proporciones cambien | Se agrega |
| Trab. rel. RQ3 | «figures that conflate discriminability with responses to TV speech» | Por qué las mezcla | Una cifra sobre todos los fragmentos cuenta igual un error en TV que uno en fondo |
| 3.1 | El AUROC de un detector con un solo punto es su BA | La cuenta | $(1 + \mathrm{TPR} - \mathrm{FPR})/2$ |
| 3.2 | Se adopta 0,5 también para los etiquetadores | Por qué | Porque sus puntajes también son probabilidades |
| 4.1 | «400 frames» | De dónde salen | «400 frames of 10 ms» |
| 4.2 | El intervalo de Silero VAD incluye el cero «because of its four usable thresholds» | Cómo pocos umbrales ensanchan el intervalo | Con cuatro umbrales, el elegido en otras sesiones puede caer lejos del mejor para la sesión evaluada |
| Conclusión | «only a low value there shows that the scores lack speech information» | Por qué solo ahí | Fuera de esos fragmentos un AUROC bajo puede venir de responder a voz que la definición etiqueta negativa |

## v2, pasada «El lenguaje del área»

Leído antes `redactar-articulo/referencias/ejemplo_erclm_v6_v7.md`. Para cada oración del resumen y de la introducción se preguntó qué concepto expresa y si usa el término del área.

- «To find out why» pasa a «To identify the causes». «shows which remedy» pasa a «identifies the remedy». «apart from» pasa a «separately from».
- «without labelled recordings from the home» pasa a «without in-domain training» en el resumen.
- «mix discriminability with» había pasado a «conflate» en el v2, y queda.
- «a matter of target definition» había salido en el v2 por «stem from the target definition».
- «usable thresholds» es una etiqueta propia que no se definió. Pasa a «the four thresholds inside its score range».
- El resto ya usa los términos del glosario y del área (discriminability, threshold-independent, all-positive baseline, false alarm, cluster bootstrap, leave-one-session-out). No se encontró un verbo de todos los días en lugar de un predicado preciso en las afirmaciones de los resultados.

**Imagen al final de cada sección (v2).** Igual que en el v1. Lo que cambia es que la intro deriva las tres causas antes de nombrarlas y que los resultados ya no vuelven a explicar las huellas que la intro dio.

## v3, pasadas «El revisor apurado» y «El largo»

Compilación 4 (corrida 41668929932), cuatro páginas, referencias desde la mitad de la columna derecha de la cuarta.

**El revisor apurado.** Se leyeron solo el título, el resumen, la introducción, la tabla, la figura y la conclusión, con las primeras oraciones de `GENERO.md` al lado.

| Lugar | Qué ve ese lector | Problema | Por qué | Qué se hace |
| --- | --- | --- | --- | --- |
| Título | La pregunta, el objeto y el escenario en 11 palabras | Ninguno | | Queda |
| Resumen, 1 | La tarea, el escenario y la propiedad de los detectores | «detect speech … without in-domain training» en presente afirma que lo hacen, cuando el artículo trata justamente de cuánto lo hacen | Se recortó el «can» por largo | Vuelve «can detect» |
| Resumen, 3 | El benchmark | «whether or not TV audio was labelled speech» se lee dos veces | Doble negación implícita | «whatever the label of TV audio» y «On recordings of one home» al principio, que sitúa |
| Resumen, 6 | El umbral validado | «other sessions» sin decir de qué | Se recortó «recording» | Vuelve «other recording sessions» |
| Resumen, 8 | El cierre | «where the label does not depend on the TV» no dice dónde | Compresión | «on clips whose label does not depend on the TV» |
| Intro 2 | El F1 trivial | «when 94.5% of the clips are positive» cuelga solo de la segunda cifra y la primera queda sin su proporción | Se agregó la cuenta en el v3 sin rehacer la oración | Cada F1 con su proporción, 67,5 y 94,5 % |
| Conclusión, control 3 | | «compare it» no dice si «it» es el detector o la BA | Pronombre | «compare that BA» |

Lo que ese lector se lleva. Ocho detectores parecen triviales en una casa con TV. Los etiquetadores sí separan la voz en vivo, el umbral por defecto les cuesta a tres y se corrige con otras sesiones, y lo que queda es la TV. Antes de comparar detectores conviene medir donde la etiqueta no depende de la definición. La tabla y la figura se entienden con su leyenda.

**El largo.** El v3 entra en cuatro páginas con lugar de sobra en la cuarta. No hace falta recortar. Se revisó si algo no mueve el argumento. Los detalles de WebRTC VAD (decisión cada 10 ms) sostienen la cuenta de las falsas alarmas, los de Silero VAD y AST sostienen las causas de 4.2, y los del corpus sostienen los límites. Nada sale.

El resumen tiene 177 palabras contra un tope provisorio de unas 170. Se recortó lo que no quitaba exactitud. Lo que queda es una oración por hallazgo, y bajar más obliga a sacar la definición de «live speech» o la del grupo de TV, que el resumen necesita para ser autocontenido. Va a `docs/PREGUNTAS.md`.

## v4, lectura propia antes de entregar (sección 5)

Compilación 5 (corrida 41669595816). Lectura entera, de corrido, sin pregunta fija. El veredicto está en `docs/REVISION.md`. Encontró dos defectos que las pasadas no habían visto.

| Lugar | Problema | Por qué pasó | Qué se hace |
| --- | --- | --- | --- |
| 4.2, segundo párrafo | «The causes differ» usa «causes», el nombre de las tres partes, para los orígenes de las pérdidas de umbral. Un término nombra dos cosas | El párrafo se escribió en el v1, antes de que la intro fijara «causes of error» como término | «The losses have different origins» |
| 4.2, primera oración | «their errors must come from the other two causes» es falso al pie de la letra, porque el AUROC de los etiquetadores no es 1 y algo de error de separación queda | Se escribió como inferencia lógica y no como lo que dicen los datos | «most of their errors come from the other two causes» |

Compilación 6 (corrida 41670270057) dio el v5. Se releyeron las páginas 3 y 4, donde están los cambios y donde termina el cuerpo. El cuerpo entra en cuatro páginas y la quinta tiene solo referencias. Una lectura completa ya no encuentra dónde volver atrás ni qué no creer. Lo que queda abierto está en `docs/REVISION.md`.

## v6, con el comentario de Gabriel sobre el v5

El comentario y su reflexión están en `docs/COMENTARIOS_GB_v5.md`. Antes se trajo la skill vigente de `main` (commit ae948b6). Se releyeron la pasada de aperturas, que tiene un punto 6 nuevo, «Una idea, un lugar» y la sección 5. Las afirmaciones reescritas se cotejaron antes con `docs/AFIRMACIONES_v6.md`, como pide el paso 4 del ciclo vigente.

Compilación 7 (corrida 41682707069) dio el primer v6. Compilación 8 (corrida 41683217106) dio el v6 entregado. Las dos en cuatro páginas, con las referencias desde la cuarta.

**Las aperturas, una al lado de la otra (punto 6).**

| Versión | Resumen, 1 y 2 | Introducción, 1 y 2 | Qué pasa |
| --- | --- | --- | --- |
| v5 | Los detectores listos para usar detectan voz sin entrenamiento en la casa. La TV produce voz que solo algunas aplicaciones deben ignorar | Los modelos listos para usar detectan voz sin datos etiquetados de la casa. Lista de detectores | La misma oración dos veces. Es lo que vio Gabriel |
| Compilación 7 | Igual | «In a living room with a television (TV), speech comes both from the people present and from the TV…». Los sistemas de órdenes con sus citas | La primera de la intro ya no repite la del resumen, pero repite casi la segunda («In a home, however, the television (TV) also produces speech»). Leídas seguidas, la apertura sigue sonando dos veces |
| Compilación 8 | Igual | «Home devices that respond to spoken commands must act on the speech of the people in the room and not on speech from a television (TV) [1, 2, 3].» «Other applications do not share this requirement, so whether TV speech is a positive depends on the application, and an evaluation of speech detection has to fix a target definition.» | El resumen sitúa desde los detectores, y la intro desde los sistemas donde importa, con sus citas. Llega a los detectores en la tercera oración, en su propio orden |

**Una idea, un lugar, buscando el mismo defecto en todo el texto.** Además de las aperturas se cruzó cada oración del resumen con la introducción y la conclusión.

- «We reanalyse the clip-level decisions that the benchmark stored» (intro 5) repetía la oración 4 del resumen. Pasa a decir qué permite tener las decisiones guardadas («these groups can be compared without running any detector again»). La oración del método que decía otra vez que se guardaron las decisiones pasa a «The stored decisions cover 21 thresholds…».
- Las respuestas de la conclusión a RQ2 y RQ3 eran casi las oraciones 6 y 7 del resumen. La conclusión ahora dice qué remedio necesita cada detector. La respuesta de 4.1 dejaba el remedio de los detectores de solo decisiones, que pasa a la conclusión, y 4.1 dice dónde está su error.
- El control 2 de la conclusión repetía «call for source information», que la conclusión ya decía. Pasa a «because a better detector would not remove them». El control 3 repetía la explicación de 4.2 y queda como remisión.

**La introducción, por la indicación de Gabriel del mismo día en `lo_aprendido.md`.** La intro nombra las partes y dice por qué importa distinguirlas. Las huellas en las métricas van al método, y cada pregunta es una. Las tres huellas del v5 (el AUROC entre voz en vivo y fondo, la BA contra el oráculo, el efecto de la voz de la TV) pasaron de la intro 4 a 3.2, una por pregunta. La intro conserva solo por qué la anotación permite aislar cada causa. RQ2 y RQ3 tenían dos preguntas cada una y ahora tienen una.

**Los dos defectos conocidos del v5.**

- La leyenda de la tabla, 4.2, su respuesta y la conclusión decían que el umbral validado recupera la pérdida de Silero VAD, cuyo intervalo [−3,8, 20,0] incluye el cero. El resumen decía lo mismo («costs three detectors…, recovered by…»). Ahora la recuperación se afirma solo para E-PANNs y AST, y para Silero VAD el texto dice que el beneficio queda incierto.
- El resumen pasó de 177 a 170 palabras. La tercera oración pasó a «A benchmark in one home…, with TV audio labelled either way», que además se lee mejor que «whatever the label of TV audio». Salieron «thus» y el «live» de «without live speech or TV». La oración del umbral habla de dos etiquetadores y no de tres detectores.

**Lectura completa del v6 (compilación 7) y lo que cambió en la 8.**

| Lugar | Problema | Por qué | Qué se hace |
| --- | --- | --- | --- |
| Intro 1 contra resumen 2 | La apertura por el escenario repetía la segunda oración del resumen | Se cambió el ángulo de la primera oración sin mirar la segunda del resumen | La intro abre por los sistemas que responden a órdenes |
| Conclusión, RQ2 | «E-PANNs and AST need only a threshold…» es falso al pie de la letra, porque RQ3 muestra que además les quedan las falsas alarmas en TV | «only» se escribió pensando solo en RQ2 | «a threshold chosen on other sessions of the same home corrects the threshold of E-PANNs and AST» |

Lo demás se leyó sin vueltas atrás. La intro es más corta, las preguntas se leen de una vez y el método abre por lo que cada pregunta necesita medir.

**Relectura de la compilación 8.** RQ3 decía «the false alarms that remain after threshold calibration», con el nombre de la segunda parte usado como acción. Pasa a «once the threshold is well placed». Compilación 9 (corrida 41683814552), cuatro páginas, referencias desde la cuarta. Es el PDF entregado. Se releyeron la página 2, donde está el cambio, y la 4, donde termina el cuerpo.
