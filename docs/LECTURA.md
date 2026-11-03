# Lecturas del borrador, pasada por pasada

Hechas el 3 de noviembre de 2026 sobre el PDF compilado (imágenes de página del artefacto de cada corrida), de a un párrafo y sin mirar lo que sigue, como un lector del área que no conoce el trabajo. Las tablas y figuras se leen donde LaTeX las imprime. Cada pasada tiene su pregunta. Las causas van junto a cada anotación y lo que se hizo, en la última columna.

## v1, corrida 41666460804. Pasada «las aperturas y el título»

Se leyeron antes cinco aperturas reales de `docs/GENERO.md` (KWS, diarización, data augmentation, SER con ALM, LALM con ruido) y las tres de introducción (audio tagging, diarization, VAD).

| Lugar | Qué sabe el lector ahora | Dónde se perdió | Por qué pasó | Qué se hace |
| --- | --- | --- | --- | --- |
| Título | Que los detectores «parecen» fallar en una casa con TV | «Seem to fail» insinúa que no fallan, sin decir qué se encontró. 13 palabras | El título se escribió como gancho y no como afirmación. Repite la forma de pregunta que en el v8 de la prueba quedó como margen de mejora | Título que dice el hallazgo central, «Television speech, not discriminability, limits AudioSet taggers as speech detectors at home», 12 palabras |
| Resumen, oración 1 | VAD es la primera etapa de sistemas de voz en casas, y la TV agrega voz de gente ausente | Nada. Nombra la tarea con su término y dónde importa, como las del género | | Se deja, sin «many» |
| Resumen, oración 2 | Que un detector listo para usar puede fallar por tres razones y una métrica no las distingue | «An aggregate metric cannot tell» es falso al pie de la letra, porque AUROC y BA juntas sí separan el umbral | Cuantificador de más | «one metric cannot tell» |
| Resumen, oración 3 | Un benchmark en una casa, ocho detectores casi en el F1 trivial | «A public benchmark recorded in one home». Un benchmark no se graba | Palabra sin referente exacto | «On a public benchmark from one home» |
| Resumen, oración 4 | Que se reanalizan decisiones por fragmento con la anotación separada | «Live speech» no se presentó en el resumen | El término del cuerpo se usó en el resumen sin glosa | «live speech, that of the people present» |
| Resumen, oraciones 5 a 7 | Un hallazgo por parte con su cifra | «TV clips» no tiene referente en el resumen | Igual que arriba | «TV clips without live speech» |
| Resumen, oración 8 | Que medir la separación donde la etiqueta no depende de la definición dice qué remedio hace falta | Al pie de la letra es falso, la separación sola no dice si hace falta otro umbral. Además usa «target definition», no presentado | El cierre resumió la recomendación en una oración que mezcla las tres medidas | «Measuring each cause on the clips where it acts thus tells which remedy a detector needs» |
| Resumen entero | | 188 palabras contra unas 170 | Cada oración arrastra una cláusula secundaria | Se recortan las cláusulas, no los hallazgos. Queda en unas 170 |
| Intro 1 | Qué hace un VAD, por qué la casa es difícil, que la TV es interferencia para un asistente y que la definición es una elección | Nada. Empieza suave, cita en la primera oración y dice la dificultad antes de lo técnico | | Se deja |

## v1. Pasada «la línea»

| Lugar | Qué sabe el lector ahora | Qué espera | Dónde se perdió | Por qué pasó | Qué se hace |
| --- | --- | --- | --- | --- | --- |
| Intro 2 | Tres familias de detectores, un benchmark con dos definiciones y el F1 casi trivial, que dice poco porque con 94,5 % de positivos el trivial ya da 0,972 | Por qué dice poco también con la otra definición | Con la TV negativa el margen era 0,055 sobre 0,806 y el texto solo explica la otra definición | Falta el paso que une la cifra con las dos definiciones | Las dos prevalencias y los dos F1 triviales en una oración, y Lipton dicho por lo que probó |
| Intro 4 | Tres grupos, la etiqueta de L y B no cambia, cada causa se mide donde actúa | | «The BA lost at the default threshold» usa el umbral por defecto y una comparación sin referente, y el oráculo recién llega en el párrafo siguiente | El concepto llega antes de que el lector lo tenga | «that the default threshold of 0.5 loses relative to the threshold that maximizes it», en una oración propia. La oración de 49 palabras se parte en tres, en el orden de las partes |
| Intro 5 | Reanálisis exploratorio, umbral entre sesiones, bootstrap | Por qué hace falta el umbral entre sesiones | Se dice que acompaña al oráculo sin decir para qué | Falta el paso, el oráculo está ajustado sobre lo que se evalúa | Se dice que el oráculo es solo un techo y que el otro da lo que alcanzaría un despliegue |
| Trabajo relacionado, RQ2 | | | Lipton vuelve con la misma afirmación que en la intro | Idea dicha dos veces | Se usa su consecuencia para elegir el umbral, sin repetir la prueba |
| Método, abordaje | | Qué decisiones salen de las preguntas | Repite la intro (AUROC L/B, el oráculo, lo exploratorio) | El abordaje y los párrafos 4 y 5 de la intro hacen lo mismo | El abordaje queda con lo que la intro no dice, BA en lugar de F1, los tres umbrales, la tasa por grupo y por qué el bootstrap vuelve a elegir los umbrales. La intro ya no menciona la re-selección |
| Resultados, cierre de RQ1 | Los etiquetadores separan, los de decisión dura no | Por qué se pasa al umbral | La subsección siguiente abre sin bisagra | Cambio de foco sin el resultado que lo provoca | «What lowers the BA of the taggers must then be the threshold or the target definition» |
| Resultados, RQ2 | El umbral validado recupera en AST y E-PANNs | | En la tabla, PANNs tiene 69,5 con el umbral validado y 71,1 en 0,5, y el texto dice que el umbral validado «recovers the loss for the taggers». El lector no se lo cree | Afirmación más amplia que lo que muestra la tabla | Se dice que en PANNs y PaSST, que pierden poco, no da una ganancia confiable (sus intervalos incluyen el cero, `informe_partes.txt`), y el cierre nombra a E-PANNs y AST. Duda de contenido anotada para Gabriel en `REVISION.md` |
| Resultados, RQ3 | Las falsas alarmas están en la TV | | «If the remaining errors came from poor discriminability, background clips would raise false alarms about as often as TV clips». Se sostiene | | Se deja |
| Conclusión | Tres respuestas, tres controles, límites | | Nada | | Se deja |

## Imagen del problema al final de cada sección, v1

- **Resumen.** En una casa con TV un número casi trivial esconde tres causas, y medidas por separado dicen que los etiquetadores separan, que el umbral cuesta y se recupera y que queda la TV.
- **Introducción.** La TV vuelve la clase positiva una elección, el F1 del benchmark no informa, un error puede venir del puntaje, del umbral o de la definición, y los grupos de CHiME-Home permiten medir cada uno.
- **Trabajo relacionado.** Nadie midió la separación de los etiquetadores en una casa, el umbral se elige mal por F1 y los trabajos sobre la TV hacen detectores nuevos sin medir cuánto error pone la definición.
- **Método.** Qué medida responde a cada causa, con qué datos y con qué salvedades de escala.
- **Resultados.** Separación buena en los etiquetadores, umbral que cuesta y se recupera, falsas alarmas en la TV que ningún umbral separa.
- **Conclusión.** Tres respuestas y tres controles aplicables.

## Lo que cambió en el esquema

Nada en el orden. El abordaje del método pierde lo que ya decía la introducción, y la introducción pierde la re-selección de umbrales del bootstrap, que pasa al abordaje.

## v2, corrida 41667509275. Pasada «lo que el lector tiene»

El cuerpo se pasa siete líneas a la página 5.

| Lugar | Qué se usa | Dónde se perdió | Por qué pasó | Qué se hace |
| --- | --- | --- | --- | --- |
| Resumen y toda la intro | AUROC | La sigla no se expande en ningún lugar | Se dio por sabida la sigla, que el área conoce pero se expande una vez | Se expande en su primer uso de la intro, sin definirla |
| Método, abordaje, y en adelante | «labelled» | Nombra dos cosas. La etiqueta de referencia («TV speech labelled negative») y la salida del detector («the percentage of clips labelled speech», «labels every clip as speech») | Una palabra con dos referentes, que en esta prueba es justo la distinción del artículo | «labelled» queda para la etiqueta y la salida del detector pasa a «classifies as speech» en el cuerpo, la leyenda de la figura y el baseline |
| Trabajo relacionado, RQ2 | «the property proved by Lipton et al.» | El lector tiene que volver a la intro para saber qué propiedad | Uso sin glosa de algo de otra sección | Glosa corta, «since F1 rewards classifying everything as positive» |
| Resultados, RQ1 | «inside its range» de Silero | El rango se dio en la sección 3.3 | Igual | «inside the range of its rescaled scores» |
| Resultados, RQ1 | «possibly from hallucinated text [15]» | El número solo no recuerda qué encontró Koenecke | Igual | «the hallucinated text that Koenecke et al. reported» |
| Intro 4 | La lista de tres grupos con aposiciones entre comas | Se lee como una lista de seis cosas | Sin dos puntos, las aposiciones se confunden con los ítems | Paréntesis para cada glosa |
| Resultados, RQ3 | «the taggers instead raise false alarms on 46 to 48 % of the TV clips» | La comparación con el fondo, que es lo que dice «instead», está en 4.1 | Número de comparación en otra sección | Se repite el «at most 3 %» del fondo en la misma oración |

## v2. Pasada «cada oración en serio»

Cada oración leída sola y al pie de la letra. Solo se anotan las que fallan.

| Oración | Qué falla | Qué se hace |
| --- | --- | --- |
| «so that later stages such as speech recognition or a voice-controlled device process only those parts» (Intro 1) | Un dispositivo no es una etapa | «later stages such as speech recognition, for instance in a voice-controlled device» |
| «each quantity tuned on the evaluated clips is paired with one that is not» (Intro 5) | Solo se ajusta una cantidad, el umbral. El cuantificador es falso | El oráculo se presenta como lo que es, ajustado sobre lo que se evalúa y por eso solo un techo, y el umbral entre sesiones como lo que alcanzaría un despliegue |
| «labelling TV speech positive labels every TV clip positive» (3.2) | Casi una tautología, no se entiende qué afirma | «the definition with TV speech labelled positive in fact labels every TV clip positive» |
| «Each has a single operating point, at which its AUROC … equals its BA» (3.3) | Un AUROC no está en un punto | «so its AUROC between two groups equals its BA between them» |
| «We reanalyze its per-clip decisions, using the separate annotation of live speech, that of the people present, and of TV audio» (resumen) | Las aposiciones se leen como una lista de tres anotaciones | «using the corpus annotation of TV audio apart from live speech, the speech of the people present» |
| «Four AudioSet taggers separate live-speech clips from clips with neither speech nor TV with an AUROC…» (resumen) | Dos «with» seguidos, no se lee de corrido | «Between live-speech clips and clips with neither speech nor TV audio, four AudioSet taggers reach an AUROC of at least 0.93» |
| «No threshold removes what remains» (cierre de RQ2) | «What remains» no tiene referente | Sale. La oración siguiente dice qué queda |
| «the target definition accounts for nearly all the false alarms left at the oracle threshold, because the detectors respond to TV speech as they do to live speech» (cierre de RQ3) | Falso para WebRTC VAD (42 % de falsas alarmas en el fondo) y exagerado, el AUROC L/TV es mayor que 0,5 | Se restringe a los etiquetadores y «almost as they do» |
| «hides three causes of error» (conclusión) | No las tres actúan en cada detector | «hides causes of error that call for different remedies» |
| «which no detector separates from live speech» (conclusión) | Con AUROC de 0,58 a 0,71 separan algo | «separates well» |
| «pipeline steps and output structure can move…» (conclusión, tercer control) | «Output structure» no tiene referente | «a rescaling step in the pipeline or a clip-level output» |

## Imagen del problema al final de cada sección, v2

Igual que en el v1. La línea se sostiene. Lo que se perdía eran referentes y términos, no el orden.
