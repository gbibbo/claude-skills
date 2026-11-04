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

**Lo que dijo el lector en frío** (título y dos oraciones del v2 en su borrador previo, con «Fail» en el título). Entendió de qué trata y por qué importa. Señaló cinco cosas.
1. «which a voice-controlled device must ignore» no dice si se refiere a la voz de la TV o también a los sonidos, y la oración no nombra la voz que el detector sí tiene que encontrar. *Causa.* La oración enumera solo lo que hay que rechazar y deja el objetivo implícito. *Se hizo.* «must separate the speech of the people present from household sounds and, for voice-controlled devices, from television (TV) speech».
2. «its scores lack information about speech» le sonó informal. *Causa.* Palabra de todos los días donde el área dice «discriminate». *Se hizo.* «its scores fail to discriminate speech from other sounds».
3. «responds to TV speech» solo es un error si la etiqueta excluye la TV. *Causa.* Faltaba el paso que vuelve error a la respuesta. *Se hizo.* «responds to TV speech that the target excludes».
4. «Fail» en el título culpa al detector de lo que puede ser un desajuste con la definición del objetivo, y da por sentada una falla que dos oraciones no muestran. *Causa.* El verbo afirma más de lo que el artículo sostiene. La respuesta del artículo es que los etiquetadores fallan poco en discriminar y yerran por el umbral y por la voz de la TV. *Se hizo.* «Err», que solo dice que hay errores y deja la causa como pregunta.
5. Que la exactitud mezcla discriminación y umbral es sabido. *Causa.* La segunda oración tiene que dar el hueco en general, como pide la skill, y lo nuevo es la tercera fuente y cómo se aísla. *Se hizo.* Se mantiene, porque la segunda oración del género trae la limitación dicha en general, y la tercera nombra el corpus con anotación separada, que es lo que permite aislar. No se adopta nombrar los remedios en la segunda oración, porque cuesta unas 15 palabras y el resumen ya está en el tope. La última oración dice el remedio que importa.

## Pasada 2, la línea (v2)

Se leyó el PDF entero preguntando si cada párrafo sale del anterior y lleva al siguiente.

| Lugar | Qué sabe el lector ahora | Qué espera | Dónde se perdió | Por qué pasó | Qué se hace |
| --- | --- | --- | --- | --- | --- |
| Intro 1 | Qué hace un detector de voz, que la casa es difícil y que la TV cuenta o no según la aplicación | Saber qué detectores se usan | La última oración salta a «several kinds of model» sin bisagra, después de hablar de aplicaciones | Las herramientas llegan al final, lejos del benchmark que las prueba, y la dificultad de la casa queda en el medio | Se reordena. Papel de la tarea, herramientas que la hacen sin reentrenar, la casa como dominio difícil para ellas, la TV según la aplicación. Así el párrafo termina donde empieza el benchmark |
| Intro 2 | El benchmark, las dos definiciones y que el F1 no supera al trivial | Por qué | Nada en la línea | | |
| Intro 3 | Tres puntos donde entra el error | Cómo se separan | Nada | | |
| Intro 4 y RQ | Los tres grupos y las tres preguntas | | Nada | | |
| Relacionado, umbral | Silero recomienda 0,5, Saerens, nuestro umbral | | El párrafo abre con un hecho (el umbral de la documentación) y no con el problema que estudiaron los antecedentes | Falta el primer paso del orden del trabajo relacionado | Abre con el problema, un umbral elegido en un dominio puede no servir en otro porque cambian las proporciones de clases y los puntajes |
| Método | Huellas, medidas, datos, detectores, pipeline | | Nada | | |
| 4.1 | Los etiquetadores discriminan, los de solo decisiones no | | Nada | | |
| 4.2, último párrafo | El oráculo de los etiquetadores con las dos definiciones y la respuesta a RQ2 en el mismo párrafo | | El párrafo hace dos cosas, cierra RQ2 y abre RQ3 | El residuo en el oráculo es premisa de RQ3 y está antes de la respuesta a RQ2 | La respuesta a RQ2 cierra el párrafo del umbral validado. El residuo pasa a abrir 4.3 como la observación que plantea la pregunta |
| 4.3 | Falsas alarmas en la TV, AUROC entre voz en vivo y TV, la figura | | «Every detector classifies 35 to 50%…» llega después de la conclusión sobre la fuente y trata de otra cosa, de los ocho detectores | La figura muestra la expectativa del primer párrafo y quedó al final del segundo | La oración de la figura va después de la expectativa, antes de las cifras de los etiquetadores |

**Imagen del problema al final de cada sección.**
- *Resumen.* Detectores sin reentrenar yerran en una casa con TV, y el reanálisis separa tres causas. Los etiquetadores discriminan, su umbral puede estar mal, y lo que queda es la voz de la TV.
- *Introducción.* El F1 del benchmark no dice por qué yerran los detectores. El error puede venir del puntaje, del umbral o de la comparación con una etiqueta que excluye la TV, y tres grupos de fragmentos aíslan cada una.
- *Trabajo relacionado.* Nadie midió la discriminación de la voz en vivo apartada de la TV, ni cuánto del error explica la TV.
- *Método.* Cada fuente se mide en los fragmentos donde deja su huella.
- *Resultados.* Los etiquetadores discriminan, el umbral por defecto cuesta mucho a tres detectores y se recupera en otras sesiones, y lo que queda son falsas alarmas en la TV que ningún umbral separa.
- *Conclusión.* Un control por respuesta.

**Lo que cambió en el esquema.** El residuo en el oráculo pasa de RQ2 a abrir RQ3.

## Pasada 3, lo que el lector tiene (v3)

El v3 compiló con el cuerpo hasta el pie de la página 4 y las referencias solas en la 5. Se leyó entero preguntando, en cada uso de un término, sigla, convención o cita, si el lector ya lo tiene.

| Lugar | Qué usa | Dónde se perdió | Por qué pasó | Qué se hace |
| --- | --- | --- | --- | --- |
| Resumen, 3 y 4 | «live and TV speech», «live speech» | «live» aparece sin atarse a «the speech of the people present» de la primera oración | El término se usa sin declararse | La primera oración dice «the live speech of the people present» |
| Resumen, 2 | «TV speech that the target excludes» | «the target» no tiene referente en el resumen | Una convención del cuerpo usada en el resumen | «that the application excludes», que remite a la primera oración |
| Intro 2 a 4, método | «live-only target», «TV-inclusive target» | Se usan desde el tercer párrafo y nunca se declaran. El segundo dice «live speech alone or live speech and TV» | El nombre se eligió en el glosario y no en el texto | Se declaran en el segundo párrafo, en cursiva, al presentar las dos definiciones |
| Intro 2 | «The figure says little» | «figure» se lee como una figura del artículo | Una palabra con dos sentidos en el género | «This result says little about the detectors» |
| Intro 4 | «how well a detector's scores separate them» | Un nombre nombra dos cosas. «separate» va para la voz en vivo contra la TV y «discriminate» para la parte 1 | El verbo de la parte no se usó donde se define la parte | «discriminate them». En todo el texto, «discriminate» queda para la voz en vivo contra los sonidos de la casa y «separate» para los demás pares |
| Método, incertidumbre | «the 58 continuous segments», «the other six sessions» | Se usan antes de que la sección de datos los presente | El abordaje va antes de los datos, como pide la skill, y no glosa | «the corpus's 58 continuous recording segments», «the other six recording sessions», que se entienden donde aparecen |
| Método, puntajes | «decision-only detectors» | El término aparece en la tabla y en 4.1 y no se declara | Nombre del glosario sin declarar | Se declara en la oración que dice que esos tres solo dan decisiones |
| 4.1 | «only four thresholds fall inside its range» | «its range» es la escala del pipeline, contada en otra sección | Uso sin glosa de algo de otra sección | «inside the range to which the pipeline maps its scores (Sec. 3.2)» |
| Resumen, 4.1, conclusión, tabla | «background sounds» y «household sounds» | Dos nombres para lo mismo | El fondo se nombró por el grupo y no por lo que contiene | «household sounds» para el sonido y «background clips» para el grupo. El epígrafe de la tabla pasa a «discriminate live speech from household sounds but separate it poorly from TV speech» |

Nada se le explica al lector que ya sepa. AUROC y BA se expanden una vez sin definirse.

## Pasada 4, cada oración en serio (v4)

Se leyó cada oración sola y al pie de la letra. Solo se anotan las que fallan.

| Lugar | Oración | Qué falla | Por qué pasó | Qué se hace |
| --- | --- | --- | --- | --- |
| Resumen, 4 | «Its four AudioSet taggers…» | «Its» puede apuntar al corpus, el sustantivo más cercano | Referente lejano | «The four AudioSet taggers…» |
| Resumen, 4 | «from other household sounds» | «other» hace de la voz en vivo un sonido de la casa | Un adverbio de más | «from household sounds» |
| Resumen, 6 | «which their scores barely separate» | Con AUROC de 0,64 a 0,71, «barely» exagera | Palabra de fuerza sin número | «separate poorly» |
| Intro 2 | «eight such detectors, used off the shelf» | Repite lo que dice «such» | Palabra de más | Sale «used off the shelf» |
| Intro 2 | «Its annotation marks… and the benchmark scored…» | Dos ideas en 40 palabras | Dos hechos unidos por «and» | Dos oraciones |
| Intro 2 | «This result says little about the detectors» | Falso al pie de la letra, dice que no superan al trivial | La oración quería decir otra cosa | «This result does not show where the detectors fall short» |
| Intro 2 | «whose threshold or target hides it» | Metáfora. Un objetivo no esconde nada | Se resumió el mecanismo en un verbo | «if its threshold is misplaced or if the target excludes speech it responds to» |
| Intro 3 | «…errs on TV speech that a live-only target excludes, which only information…» | «which» no tiene un referente claro | Una oración con tres ideas | Se parte. El error se nombra como sujeto del remedio |
| RQ2 y RQ3 | Dos preguntas en cada una | La skill pide una pregunta por parte (indicación del 3 de noviembre sobre el v10 de ERC-LM) | Cada rótulo juntaba la medida y la intervención | RQ2 pregunta si el umbral validado recupera lo que pierde el umbral por defecto. RQ3 pregunta cuánto del error que queda cae en los fragmentos con TV |
| Relacionado, umbral | «usually keeps the threshold of its documentation» | «usually» no tiene respaldo | Generalización sin fuente | «Without such an adjustment, a detector used off the shelf runs at the threshold of its documentation» |
| Relacionado, fuente | «reported… figures that conflate» | «figures» se lee como figuras | Doble sentido | «results» |
| Método | «each question is measured where its trace shows» | Una pregunta no se mide | Verbo equivocado | «each question is answered with the clips and the measure where that signature shows» |
| Método | «no better than chance at any threshold» | El ordenamiento no depende del umbral | Mezcla de AUROC con decisiones | Sale «at any threshold» |
| Método | «adds false alarms only on TV clips» | Vale solo con la definición de voz en vivo | Falta la condición | «Under the live-only target, …» |
| Método | «measures the positive rate, the percentage…, in each group, the share…» | La aposición dentro de una lista obliga a releer | Lista con incisos | Dos oraciones |
| 4.1 | «they fail in different ways» | Contradice «err» del título y da por sentada la falla | Verbo heredado del v1 | «they err in different ways» |
| 4.2 | «their error must come from the threshold or from TV clips» | «must» es falso, también hay etiquetas débiles | Fuerza de más | «should lie in» |
| 4.2 | «A misplaced threshold would lower BA at the default threshold below BA at the oracle threshold» | Tautología. Ningún umbral supera al oráculo | La huella se dijo como desigualdad y no como tamaño | «would show as a large gap between BA at the default and at the oracle threshold» |
| 4.3 | «even at their oracle thresholds the taggers miss 34 to 54%» con la TV como voz | «oracle threshold» por defecto es el de la voz en vivo | Falta la definición del oráculo | «at their oracle thresholds for that target» |
| 4.3, respuesta | «nearly all the error that remains… falls on TV clips» | Falso. En el oráculo, las pérdidas de voz en vivo (10 a 17 %) también son error. Lo que cae casi todo en la TV son las falsas alarmas | Se generalizó de las falsas alarmas al error | «nearly all the false alarms that remain» |
| 4.3, respuesta | «because the scores respond to speech regardless of its source» | Depende de la conjetura, porque la TV puede subir los puntajes con audio que no es voz | Se cerró con la interpretación y no con lo medido | «because TV audio raises their speech scores toward those of live speech» |
| Conclusión, 1 | «err for different reasons» | Vacía | Apertura de relleno | Sale. El párrafo abre con la respuesta a RQ1 |
| Conclusión, 1 | «WebRTC VAD and the Whisper models do not» | Con AUROC de 0,63 a 0,77 discriminan, pero mal | Negación absoluta | «discriminate it poorly» |
| Conclusión, 1 | «What remains for the taggers is TV speech» | La anotación marca la fuente, no la voz | Se nombró el contenido conjeturado | «TV clips» |
| Conclusión, 2 | «Before adopting a default threshold…, select it» | Contradictoria, antes de adoptar el umbral por defecto se elige otro | La forma «Before…» forzada | «Instead of adopting…, select one…» |

Cotejado con el registro. Cambian R3.5 (falsas alarmas y no error) y la respuesta de la conclusión. Ninguna cifra cambia.

## Pasada 5, una idea en un lugar (v5)

El v5 compiló con el cuerpo en la página 4 y las referencias en la 5. Se listaron las ideas del texto con cada lugar donde aparecen y se eligió el lugar donde mejor sirven.

| Idea | Dónde aparecía | Dónde queda | Por qué ahí |
| --- | --- | --- | --- |
| Voz en vivo y fondo tienen la misma etiqueta con las dos definiciones | Intro 4, RQ1, método (discriminación) | Intro 4. El método y RQ1 la usan sin volver a explicarla | Ahí se deriva cómo la anotación aísla las tres fuentes |
| Las definiciones difieren solo en los fragmentos con TV | Intro 4, RQ3, método (fuente), 4.3 | Intro 4, y 4.3 como premisa breve de su inferencia | En 4.3 sostiene un «so». En RQ3 y el método repetía |
| 67,5 y 94,5 % de positivos | Intro 2 y datos | Intro 2 | Ahí explica el F1 del clasificador trivial. Datos da solo los conteos |
| Silero VAD recomienda 0,5 | Relacionado (umbral) y método | Método | Es una decisión de método. El trabajo relacionado dice solo que sin ajuste se usa el umbral de la documentación |
| La huella de cada fuente («scores without information would rank… no better than chance», «a misplaced threshold lowers accuracy…», «a response to TV speech adds false alarms only on TV clips») | Método y la primera oración de cada subsección de resultados | Resultados, como expectativa | El método pasa a decir el requisito de cada pregunta y la decisión que sale de él. Lo que se esperaría ver, si una causa fuera cierta, abre cada resultado |
| El umbral validado no usa etiquetas de la sesión evaluada | Método y 4.2 | Método | Es la definición |
| El oráculo es el mejor umbral para los fragmentos evaluados | RQ2 y método | Método | «oracle threshold» es un término del área y RQ2 lo usa sin glosa |
| Un fragmento es voz si lo es alguno de sus cuadros | Método y 4.1 (WebRTC) | Método. 4.1 remite («with max-pooling over its 400 frames») | |
| El benchmark mezcla discriminación y respuesta a la TV | Intro 2 y relacionado (fuente) | Intro 2. El relacionado remite | |
| Cifras en las respuestas y en la conclusión | «12 to 19 points» en la respuesta a RQ2 y en la conclusión, 0,05 y 0,80 en un control | Solo en el párrafo que las mide | La skill pide que las respuestas y la conclusión no repitan cifras del cuerpo |

**El segundo control de la conclusión.** Al sacarle las cifras quedó a la vista que era una práctica de manual, elegir el umbral en datos etiquetados del dominio. Lo que el artículo agrega es cómo reconocer que el problema es el umbral, un AUROC alto con una BA baja en el umbral por defecto. El control pasa a pedir que se informe la BA en el umbral por defecto al lado del AUROC, con lo que esa combinación indica y quién la corrige. Aplicado al propio caso lleva a la conclusión, porque E-PANNs y AST tienen AUROC de 0,93 y 0,96 y BA cercana a 56 % en 0,5, y otras sesiones lo corrigen.

**La conclusión** gana una última oración que responde el título para los etiquetadores, sin cifras.

**Lo que cambió en el esquema.** El abordaje del método dice requisito y decisión. Las huellas pasan a la expectativa que abre cada resultado.

## Pasada 6, cada enunciado se explica a sí mismo (v6)

El v6 compiló con el cuerpo en la página 4 y las referencias desde el pie de esa página. Se leyó cada enunciado solo, preguntando si se entiende qué afirma y por qué es verdad sin abrir la cita ni ir a otra sección.

| Lugar | Enunciado | Qué falta | Qué se hace |
| --- | --- | --- | --- |
| Intro 2 | «an uninformative classifier maximises F1 by doing exactly that [14]» | El porqué está en Lipton | Se escribe en la oración, su precisión queda en la prevalencia etiquete lo que etiquete, así que etiquetar todo maximiza la exhaustividad |
| Relacionado, discriminación | «Dinkel et al. … evaluated it on real-world recordings, which suggests that a tagger's speech output carries information…» | La inferencia necesita que el VAD haya funcionado, y el texto no lo dice ni el contenido lo da | Se achica a lo que se sostiene, el enfoque supone que la salida de voz de un etiquetador lleva información sobre la voz fuera de AudioSet |
| Método, puntajes | «at which its AUROC between two groups equals its BA between them» | El porqué no está | «since a ROC curve through one point has area (1 + hit rate − false-alarm rate)/2» |
| 4.1 | «possibly from hallucinated text [15]» | Hay que recordar el trabajo relacionado | «possibly from text that Whisper hallucinates on audio without speech [15]» |
| 4.2 | «against 0.80 for PANNs, which max-pools its frame-wise scores» | No dice por qué el máximo sube el umbral | «and so gives a clip the score of its most speech-like frame» |
| 4.3 | «a media-sound detector such as that of Papayiannis et al. [12]» | Hay que volver al trabajo relacionado para saber qué detecta | «such as the media-sound detector of Papayiannis et al. [12], which flags when a TV is on» |

El resumen dice «three errors with different remedies» sin nombrarlos. Se decide en la pasada del largo, con el conteo de palabras, porque nombrarlos cuesta unas ocho.

## Pasada 7, el lenguaje del área (v7)

Antes de leer el PDF se releyeron las introducciones de 2302.10014 y 2602.06823 del corpus del género y `referencias/ejemplo_lenguaje_cientifico.md`. Después, para cada oración del resumen, de la introducción, de las respuestas y de la conclusión, se preguntó qué concepto expresa y si lo dice con el término del área.

| Lugar | Decía | Concepto | Pasa a |
| --- | --- | --- | --- |
| Resumen, 2 | «its accuracy does not show whether…» | Una cifra que mezcla causas | «a single accuracy figure conflates…» |
| Resumen, 3 | «We separate them» | Aislar fuentes de error | «We isolate them» |
| Intro 1 | «without retraining for the domain where it runs» | Adaptación al dominio | «without adaptation to the target domain» |
| Intro 2 | «The benchmark scored each detector» | Evaluar. «score» es la salida del detector | «evaluated each detector» |
| Intro 2 | «does not show where the detectors fall short» | La fuente del error | «does not identify the source of their errors» |
| Intro 2 | «would therefore come close to the baseline» | | «would therefore approach the baseline» |
| Intro 3 | «a threshold that does not match the distribution of scores in the home costs accuracy that another threshold would restore» | Umbral mal ubicado para la distribución de puntajes del dominio | «a threshold misplaced for the score distribution of the home costs accuracy that re-estimating it would restore» |
| Intro 4 | «Its annotation splits the clips» | Partición | «partitions» |
| Intro 4 | «so how well a detector's scores discriminate them does not depend on the definition» | Invariancia | «so discrimination between them is invariant to the target definition» |
| RQ1 | «lack information about live speech in this home» | Información discriminativa | «lack discriminative information about live speech in this domain» |
| Relacionado, umbral | «re-estimated the new class proportions… adjusted the classifier's probabilities», «no model of the class proportions» | Probabilidades a priori y a posteriori | «re-estimated the class priors of the new domain… adjusted the classifier's posterior probabilities», «no model of the class priors» |
| Método | «a measure of how well the scores discriminate live speech that depends neither on a threshold nor on the target definition» | Independiente del umbral, invariante a la definición | «a measure of discrimination that is threshold-independent and invariant to the target definition» |
| Método | «the accuracy of decisions, which a misplaced threshold lowers while AUROC stays intact» | Medida que depende del umbral | «a threshold-dependent measure, which a misplaced threshold degrades while leaving AUROC unchanged» |
| Método | «it serves as a ceiling» | Cota superior | «it serves as an upper bound» |
| 4.1 | «The four taggers are far from it» | | «The four taggers are well above chance» |
| 4.1 | «they detect 83 to 90% of the live-speech clips with at most 3% false alarms» | Tasas de aciertos y de falsas alarmas | «they reach hit rates of 83 to 90% on live-speech clips at false-alarm rates of at most 3% on background clips» |
| 4.1, respuesta | «another rule for aggregating frames» | | «another frame aggregation rule» |

Los nombres de las partes se mantienen. «Discrimination» es el término de la teoría de detección de señales para lo que mide el AUROC, «decision threshold» es el del área y «speech source» nombra lo que falta en los puntajes, la información sobre de dónde viene la voz, que es el término de los trabajos citados (fuente, dispositivo, medios).

## Pasada 8, el revisor apurado (v8)

Se leyeron solo el título, el resumen, la introducción, la figura con la tabla y la conclusión del PDF del v8, y antes las primeras oraciones reales de `docs/GENERO.md`.

- **Primera oración del resumen.** Sitúa la tarea con su término, dice dónde importa y qué exige, sin cifras y sin un «may». Tiene 27 palabras, dentro del 80 % central del género (de 15 a 29). Se queda.
- **Segunda oración del resumen.** Tenía 39 palabras y una lista de tres causas larga con su aposición al final. Un revisor la tiene que leer dos veces. *Causa.* Se le sumaron en pasadas anteriores «that the application excludes» y «three sources of error with different remedies», cada uno por un buen motivo, y la oración creció sin rearmarse. Con la primera oración que ya dice que un dispositivo de órdenes debe rechazar la voz de la TV, «that the application excludes» sobra. *Se hace.* «When an off-the-shelf detector errs there, its accuracy conflates poor discrimination of speech from other sounds, a misplaced threshold and responses to TV speech, although each calls for a different remedy.» Treinta y una palabras y un solo referente para «each».
- **Lo que se lleva el revisor.** Del resumen, que los etiquetadores discriminan, que su umbral por defecto puede estar mal y otras sesiones lo corrigen, y que sus falsas alarmas caen en la TV. De la conclusión, las mismas tres respuestas sin cifras y tres controles. Resumen y conclusión dicen lo mismo con la misma fuerza.
- **¿Suena a un colega?** Sí. Las aperturas no explican lo que el lector sabe, citan desde la primera oración de la introducción y la primera oración del resumen afirma algo preciso.
- **Algo que la pasada vio en el PDF.** El cuerpo del v8 pasa a la página 5 por unas tres líneas, y hay una línea corta («provide.»). Va a la pasada del largo.

## Pasada 9, el largo (v9 y v10)

**¿Qué dice el artículo?** Dos cosas. Que la cifra agregada de un benchmark doméstico mezcla tres fuentes de error que la anotación separada de voz en vivo y TV aísla, y que en esta casa los etiquetadores discriminan bien la voz en vivo, su umbral por defecto puede estar mal y otras sesiones lo corrigen, y sus falsas alarmas caen en la TV. Los resultados que no sostienen ninguna de las dos son las conjeturas sobre Whisper y WebRTC VAD y la conjetura de la TV sin voz con la definición que incluye la TV. Serían los primeros en salir, pero el contenido es fijo (`docs/CONTENIDO.md`) y se quedan, dichos en pocas oraciones y con su fuerza de conjetura.

**El v9 pasaba a la página 5 por dos líneas** (la conclusión terminaba ahí). Antes de tocar contenido se buscaron con `scripts/lineas_cortas.py --max 22` las líneas cortas del cuerpo y se reescribió cada párrafo para subir esa palabra, cambiando una expresión por otra más corta o más precisa, sin sacar premisas ni referentes.

| Línea corta | Párrafo | Reescritura |
| --- | --- | --- |
| «detector.» | Resumen, última | «information on the source of the speech, not a better detector» |
| «main?» | RQ1 | Sale «in this domain», que los fragmentos ya dicen |
| «recovers.» | Relacionado, umbral | «class priors», «an off-the-shelf detector», «what this recovers» |
| «scores.» | 4.3, primero | «between those of the other two groups» |
| «provide.» | 4.3, segundo | «a media-sound detector that flags when a TV is on [12] could provide», sin el triple «which» |
| «for the two taggers.» | 4.2, respuesta | «the cross-validated threshold», el término, en vez de describirlo |
| «concave ROC curve.» | 4.1 | «the range of its rescaled scores» |
| «the live-only target.» | Método, fuente | La lista de medidas sin «that falls» |

Con eso el v10 terminó el cuerpo en la página 4, con las referencias desde el pie de esa página. Quedaban «target.» (7 caracteres, en el método) y «rate)/2.» (8). El v11 dice «Unless noted» y «through them», y las dos suben.

## Lectura de entrega (v11)

Se leyó el v11 entero, de corrido, sin una pregunta de pasada. No se encontró dónde volver atrás, qué no entender ni qué no creer. Quedaron tres defectos chicos, que el v12 corrigió. En el resumen, «although each calls for a different remedy» decía una concesión donde la lógica es un contraste, y pasa a «yet». En la introducción, «evaluated» aparecía en dos oraciones seguidas, y la segunda pasa a «It reported results for each detector». En el trabajo relacionado, el cierre del párrafo de RQ3 hablaba del error y la pregunta es por las falsas alarmas. Ese cierre nuevo dejó una línea de cuatro caracteres, y el v13 lo reescribe como «RQ3 measures how many of the detectors' false alarms fall on TV clips». El veredicto y lo que queda débil están en `docs/REVISION.md`.

## Vuelta 1 de la evaluación externa (v13)

La sesión que coordina corrió el jurado y los dos lectores en frío sobre el v13 (`docs/EVALUACION_v13.md`). El jurado pasó y los lectores encontraron dos de los cuatro problemas de la pasada «El lector apurado, en frío». Cada punto se trató como síntoma y se pensó hasta su causa antes de tocar el texto. Los lectores son el mismo modelo, así que sus pedidos se deciden contra el registro.

**La causa común de 1, 2, 5 y 6.** El resumen y la conclusión decían el resultado con su interpretación («TV speech», «the source of the speech», «not a better detector», «nearly all the taggers' false alarms») y no con la medida que lo sostiene (las tasas en los fragmentos con TV y en los de fondo, el AUROC entre voz en vivo y TV). La pasada de cada oración en serio lo encontró en la respuesta a RQ3 del v4 y lo corrigió ahí, pero no buscó el mismo problema en el resumen ni en la conclusión. La skill pide buscar en todo el artículo el problema que se encuentra en un lugar. Además, el registro mismo estaba mal en dos entradas (C2 y R1.3), porque el cotejo del control con el propio caso se hizo de memoria y no fila por fila sobre la tabla.

| Síntoma | Causa | Qué se hace |
| --- | --- | --- |
| 1. Los lectores se llevan que los puntajes responden a la voz de la TV | El resumen decía «responses to TV speech» y «the source of the speech», la introducción «errs on the TV speech», y 4.3 «separating live from TV speech». Lo medido es que los fragmentos con TV y sin voz en vivo suben los puntajes, y la anotación marca la fuente, no la voz (R3.1) | Donde el texto dice lo medido, pasa a «TV audio», «the TV» o «TV clips», y el remedio a «a cue that separates live speech from TV audio» o «the source of the sound». «TV speech» queda solo en la motivación (lo que un dispositivo debe ignorar) y en la conjetura de 4.3, marcada como tal |
| 2. «not a better detector» va más allá de lo medido | La frase contrapone dos cosas que no se excluyen. Un detector que usa la fuente también es un detector mejor. Lo que el artículo sostiene es más chico, que mejorar la discriminación entre voz y sonidos de la casa no quitaría esas falsas alarmas, porque los etiquetadores ya la tienen (R1.1) y no separan la voz en vivo de la TV (R3.2) | «not for better discrimination of speech from household sounds», en el resumen y en la conclusión |
| 3. El segundo control, aplicado a la tabla, señala el umbral de PANNs y de PaSST, y el umbral validado no los mejora | El control comparaba el AUROC entre voz en vivo y fondo, que no depende de la definición, con la BA, que cuenta los fragmentos con TV como negativos. Un AUROC alto con una BA baja tiene dos causas posibles en este artículo, el umbral o la TV, que es justo lo que el artículo separa. El control contradecía su propio argumento. C2 del registro decía que en PANNs no señalaba nada, sin haberlo aplicado a su fila | El control pasa a juzgar el umbral por la distancia entre la BA en el umbral por defecto y en el oráculo, que es la huella que usa 4.2. Aplicado a la tabla, señala a E-PANNs, AST y Silero VAD, y no a PANNs (menos de un punto) ni, con fuerza, a PaSST (4,8). El umbral validado recupera los dos primeros y cambia menos de tres puntos a PANNs y PaSST. C2 se marca refutado |
| 4. «discriminate poorly» para los detectores de solo decisiones | El método decía que con un solo punto el AUROC es la BA, y no sacaba la consecuencia, que ese AUROC no separa la discriminación del punto de operación. La respuesta a RQ1 afirmaba entonces más de lo que la medida permite, y el mismo texto conjetura que otra regla de agregación bajaría las falsas alarmas de WebRTC VAD | El método saca la consecuencia en la misma oración. La respuesta a RQ1 dice que sus decisiones separan mal la voz en vivo de los sonidos de la casa y que, sin puntaje que volver a umbralizar, su remedio es otro detector u otra regla de agregación. Coincide con el contenido («separan mal») sin atribuirlo a la discriminación. R1.3 se marca refutado. El primer control de la conclusión dice que ese AUROC necesita puntajes |
| 5. El resumen y la conclusión dicen distinto RQ2, y la conclusión generaliza a «the taggers' errors» | El resumen hablaba de dos etiquetadores, la conclusión de tres detectores, y la última oración de la conclusión le daba a los cuatro etiquetadores un umbral mal puesto que tienen dos. El criterio de «misplaced» no estaba escrito, así que PaSST, que pierde 4,8 puntos, quedaba sin clasificar | 4.2 dice que PaSST y PANNs tienen el umbral por defecto cerca del oráculo y que el umbral validado les cambia menos de tres puntos, lo que se lee en la tabla. La respuesta a RQ2 y la conclusión nombran a E-PANNs, y a AST y Silero VAD por sus puntajes reescalados. El resumen habla de los dos etiquetadores. La última oración de la conclusión se limita a las falsas alarmas de los etiquetadores |
| 6. «nearly all the taggers' false alarms» puede ser un efecto de la proporción | Con 525 fragmentos con TV y 107 de fondo, la mayoría de las falsas alarmas caería en la TV aunque las tasas fueran iguales. El resumen, RQ3 y la conclusión usaban la parte, que depende del tamaño de los grupos, y no la tasa, que no | RQ3 pasa a preguntar si el audio de la TV sube los puntajes tanto que ningún umbral separa los fragmentos con TV de los de voz en vivo. El método dice que RQ3 compara grupos de tamaños muy distintos y por eso usa tasas y AUROC. 4.3 da primero la tasa (46 a 48 % contra 3 % o menos) y después la parte, con la razón de cinco a uno que la explica. El resumen da la tasa |
| 7. «from about 56% to 74%» sin referente | Para ahorrar palabras, la cifra juntó dos detectores y perdió el referente del oráculo, que quedó solo en el cuerpo | El resumen dice cuánto cuesta el umbral por defecto frente al mejor umbral, unos 18 puntos en cada uno de los dos etiquetadores, y que el umbral elegido en otras sesiones lo recupera |
| 8. El revisor de cinco minutos no encuentra el oráculo, el umbral validado, las dos definiciones, el AUROC de † ni el corpus | Esos términos se definían en el método, y el revisor apurado lee las preguntas, los epígrafes y la conclusión. El epígrafe de la tabla definía sus rótulos pero no los términos dentro de ellos. El título de la figura decía algo más débil («between») que lo que el texto saca de ella. El resumen decía «a living-room corpus» y no el nombre ni que es una sola casa. «each for its own reason» no daba razones | El epígrafe de la tabla define los tres grupos, las dos definiciones, los tres umbrales y qué significan † y ‡. El de la figura afirma lo que el texto usa, que todo detector clasifica la TV como voz más seguido que el fondo y los etiquetadores la mitad de las veces. El resumen nombra CHiME-Home y un living. La conclusión da las razones de WebRTC VAD y Whisper en una cláusula. No se adoptan los intervalos en la tabla ni nombrar el benchmark, que son contenido nuevo o el doble ciego |
| Hueco en la página 3 | La sección 4 empezaba al pie de la columna izquierda con una oración sola, y el encabezado de 4.1 no cabía. LaTeX repartió el espacio sobrante en el pegamento estirable alrededor del encabezado, porque el formato llena cada columna hasta abajo | Se controla en el PDF del v14 y se corrige ahí, según dónde caigan la tabla y los encabezados |

**Lo que no se adopta.** Analizar las pérdidas de voz en vivo, probar la clase Television de AudioSet, sumar intervalos a la tabla o pruebas de significación. Son contenido nuevo. La conclusión ya limita su última oración a las falsas alarmas.

**Lo que cambió en el esquema.** RQ3 pasa de dónde caen las falsas alarmas a si el audio de la TV sube los puntajes tanto que ningún umbral separa los fragmentos con TV de los de voz en vivo. El método de RQ3 dice su requisito, comparar grupos de tamaños muy distintos.

## Vuelta 2 de la evaluación externa (v14)

La sesión que coordina corrió el jurado y los dos lectores en frío sobre el v14 (`docs/EVALUACION_v14.md`). El jurado pasó y de los cuatro problemas de la pasada del lector apurado quedó uno, el primero. Los dos lectores se llevan conclusiones más fuertes que el registro, y las dos vienen del resumen.

**La causa común.** En la vuelta 1 se corrigió que el resumen dijera la interpretación en lugar de la medida. Quedó otra forma del mismo problema. Al apretar el resumen hasta 170 palabras se cayeron las premisas que limitan cada afirmación (que el AUROC de los detectores de solo decisiones es de un punto, que la pérdida de AST viene del reescalado del benchmark, que L/TV está por encima del azar). Cada oración era verdadera para quien leyó el cuerpo y más fuerte para quien no. La pasada del revisor apurado la hice yo, sabiendo lo que el resumen quería decir. Esta vez, antes de compilar, se leyeron el resumen, el epígrafe de la tabla, las preguntas y la conclusión solos, oración por oración, al lado de lo que dice el cuerpo (tabla al final).

| Síntoma | Causa | Qué se hace |
| --- | --- | --- |
| 1. Los otros cuatro detectores «discriminate poorly» | El resumen nombraba la mala discriminación como primera causa y dos oraciones después decía que los otros detectores «separate them less well». Juntas se leen como mala discriminación, y el registro (R1.2, R1.3) no lo permite para un AUROC de un punto ni para el 0,801 de Silero VAD, probablemente subestimado | El resumen dice que los VAD y los Whisper ofrecen demasiado pocos puntos de operación para juzgar su discriminación, que es lo que el método sostiene para los cuatro. La conclusión dice que sus decisiones separan mal y que un solo punto no distingue mala discriminación de un punto de operación mal ubicado |
| 2. El umbral por defecto de AST como falla del detector | El resumen decía «For two taggers the default threshold costs about 18 points» y la pérdida de AST viene del reescalado del benchmark (R2.2). La premisa estaba en el cuerpo y en la conclusión, no en el resumen | «For two taggers, one with benchmark-rescaled scores». La respuesta a RQ2 y la conclusión dicen «through the benchmark's rescaling» |
| 3. «no threshold separates TV clips from live-speech clips» | La frase absoluta resumía una del cuerpo que es más precisa, «No threshold can then detect most live speech without many false alarms on TV clips». Con L/TV de 0,64 a 0,71 los puntajes separan algo, por encima del azar. R3.5 sostenía la frase fuerte sin cotejarla con la tabla | RQ3 pasa a «How far does TV audio raise the detectors' scores toward those of live speech?». La respuesta y la conclusión dicen que los puntajes separan los fragmentos con TV de los de voz en vivo «only weakly», como el resumen y el epígrafe. La oración precisa del cuerpo se queda. R3.5 se marca refutado |
| 4. La nota † de la tabla parece un error | La nota comprimió «its AUROC between two groups equals its BA between them» en «AUROC equals BA», y la BA de la tabla cuenta los fragmentos con TV como negativos, así que no coincide con el AUROC entre voz en vivo y fondo | «at a single operating point, so the BA columns coincide and AUROC equals BA between the same two groups» |
| 5. El segundo control es denso y discute un control que el artículo no propone | La cláusula «not by a high AUROC beside a low BA» venía del control del v13 que la vuelta 1 refutó. Era el diario de cómo se llegó y no el control | «Judge a default threshold by its BA gap to the oracle threshold, because only a large gap points to a threshold that other labelled sessions can re-estimate» |
| 6. «poor discrimination» se lee como discriminación entre voz en vivo y TV | La vuelta 1 sacó el objeto («of speech from other sounds») para ahorrar palabras | «poor discrimination of speech from household sounds» |
| 7. Referentes del resumen (los 18 puntos, «recovers», «the best threshold», «the other detectors») | El ahorro de palabras quitó el referente de la cifra y el nombre de los otros detectores | «against the best threshold», que separa ese umbral del elegido en otras sesiones. Los otros detectores se nombran («the voice activity detectors and Whisper models»). «recovers» queda, porque el umbral validado llega a medio punto del oráculo (R2.3). El criterio del mejor umbral y su conjunto de negativos los define el epígrafe de la tabla, y no caben en el resumen |
| 8. La respuesta de RQ2 en la conclusión no dice lo de Silero VAD ni lo de PANNs | La conclusión resumía solo a los dos etiquetadores | La conclusión suma que el umbral validado recupera la pérdida de Silero VAD con un intervalo que incluye el cero. Lo de PANNs y PaSST queda en el cuerpo (cambian menos de tres puntos), porque la conclusión no repite cifras y no son parte de la respuesta |

**Lo que se perdió y por qué se acepta.** El resumen ya no dice que las falsas alarmas no piden mejor discriminación entre voz y sonidos de la casa, ni la tasa de 3 % o menos en el fondo. Las dos cosas se siguen de la cuarta oración, que da el AUROC de 0,93 o más, y están en la conclusión y en el cuerpo. Hicieron falta las palabras para las premisas que limitan las afirmaciones.

**El resumen, el epígrafe, las preguntas y la conclusión, al lado del cuerpo.** Se leyeron solos, como los leen los lectores en frío.

| Texto para el lector apurado | Lo que dice el cuerpo | ¿Dice más? |
| --- | --- | --- |
| Resumen, «Its accuracy conflates poor discrimination of speech from household sounds, a misplaced threshold and responses to the TV» | Introducción, tres puntos donde entra el error | No |
| Resumen, «whereas the voice activity detectors and Whisper models offer too few operating points to judge their discrimination» | Método, un solo punto no separa discriminación de punto de operación. 4.1, el 0,801 de Silero VAD probablemente subestimado | No. Dice menos que «their decisions separate … poorly», que queda para la conclusión |
| Resumen, «For two taggers, one with benchmark-rescaled scores, the default threshold costs about 18 balanced-accuracy points against the best threshold, which a threshold selected on other recording sessions recovers» | 4.2, 19,2 y 18,0 puntos frente al oráculo, AST por la softmax, el umbral validado a medio punto del oráculo | No |
| Resumen, «classify as speech about half of the TV clips without live speech, and separate them only weakly from live-speech clips» | 4.3, 46 a 48 % y L/TV de 0,64 a 0,71 | No |
| Resumen, «These false alarms call for a cue that separates live speech from TV audio» | 4.3, «Separating the two requires information about the source of the sound» | No |
| Epígrafe, † | Método, AUROC igual a BA entre los mismos dos grupos | No |
| RQ3 | Pregunta abierta, sin respuesta adelantada | No |
| Conclusión, RQ1 | 4.1 y método | No |
| Conclusión, RQ2 | 4.2, con el intervalo de Silero VAD | No |
| Conclusión, RQ3 | 4.3, «only weakly» | No |
| Conclusión, «not for better discrimination of speech from household sounds» | 4.1 (los etiquetadores discriminan) y 4.3 | No. Vale para las falsas alarmas en la TV |
| Controles 1 a 3 | 4.1, 4.2 y 4.3, aplicados fila por fila en C2 del registro | No |
