# Lecturas del v4

Hechas el 28 de octubre de 2026 sobre el PDF compilado por Actions en la rama `prueba-desde-cero-vad` de `gbibbo/claude-skills`, de a un párrafo y sin mirar lo que sigue, como un lector de ICASSP que no conoce el trabajo. Se leyeron las imágenes de página y el texto que `pdftotext` saca del PDF, nunca el `.tex`. Las tablas y figuras se leen donde LaTeX las imprime. Cada pasada tiene una pregunta, anota por párrafo qué sabe el lector y dónde se pierde, y escribe la causa antes de reescribir.

La pasada 0 lee el PDF del v3 con la pregunta de Gabriel y es la que mandó a rehacer el esquema. Las pasadas 1 a 5 leen los PDF sucesivos del v4.

## Pasada 0. El v3 leído de corrido, con «poco claro, poco lineal»

PDF del v3 en `pdf_prueba_v3b/paper/paper_v3.pdf` del scratchpad.

| Lugar | Qué sabe el lector ahora | Dónde se perdió | Por qué pasó |
| --- | --- | --- | --- |
| Resumen, 1 | Que los errores de un detector en una casa pueden venir de tres lugares | No sabe todavía que los detectores fallan ni cuánto. «a label that counts TV speech as non-speech» como fuente de error de un detector lo desconcierta, porque la etiqueta no es del detector | El concepto llega antes que la observación que lo pide. El resumen abre con una taxonomía |
| Resumen, 3 a 6 | Cuatro hechos sueltos | Cada oración habla de un grupo distinto (cuatro etiquetadores, dos etiquetadores y Silero VAD, «two losses», los etiquetadores, ningún detector). «Two losses come from a rescaling» no dice cuáles y suena a que los resultados son un artefacto | El sujeto cambia sin aviso, y el reescalado del pipeline, que es una rama lateral, entra al resumen |
| Resumen, al final | | No puede decir en una oración qué se encontró | Falta la línea, son cifras en fila |
| Intro 1 | Detectores, TV, corpus, dos etiquetas, benchmark, F1 trivial, tres causas, remedios | Lee cinco oraciones sin saber adónde van. El problema llega en la sexta de nueve | El párrafo hace tres cosas (el marco, la observación y las causas con sus remedios) |
| Intro 2 | Tres partes con nombre y sus huellas | Las tres causas del párrafo anterior vuelven con otro nombre (ranking, decision rule, definition) y tiene que emparejarlas. Las huellas hablan de «clips whose label does not depend on how TV is counted» y de «clips with TV but no live speech» antes de que el párrafo siguiente defina los grupos, así que vuelve atrás al leerlo | Un concepto con dos nombres y una referencia hacia adelante |
| Intro 3 y RQ | Los grupos y las preguntas | Las preguntas repiten las huellas por tercera vez | La huella se dice en el párrafo de las partes, en el de los grupos y en las preguntas, y en resultados una cuarta vez |
| Trabajo relacionado | Lo que se sabía, por pregunta | «Three lines of work bear on how well…, each only indirectly» no dice nada. «better than the VADs do» compara con algo que el párrafo no trató | Apertura vacía y comparación sin referente |
| Método, abordaje | | Empieza por «For RQ2». RQ1 no tiene medida en el abordaje | El orden de las preguntas no se respeta |
| Método, datos | | Los grupos se definen otra vez | Repetición |
| Resultados RQ1 | Los etiquetadores ordenan bien | La respuesta a RQ1 tiene tres sujetos (etiquetadores, WebRTC y reconocedores, Silero VAD) y no dice a quién sigue el resto | Falta decir que la línea sigue a los que tienen umbral |
| Resultados RQ2 y RQ3 | | Cada oración repite «under the live-speech label» y «at the best threshold». El último párrafo de RQ3 cambia de etiqueta sin decir por qué | La convención no se fijó una vez, y falta la bisagra del cambio de etiqueta |

**Imagen al final del v3.** «Hay tres causas y cada una se mide distinto», sin una respuesta de conjunto. El lector entiende cada párrafo y no la historia.

**Reflexión.** Las pasadas del v3 leyeron cada oración sola y cada una resistía. Lo que falla no está en las oraciones sino entre ellas.
- El orden pone el marco antes de la observación.
- Los nombres se duplican.
- Las huellas se adelantan a los grupos y se repiten.
- El sujeto cambia sin aviso.
- La rama lateral del pipeline reaparece en cinco lugares.

Como varias causas están en el orden de la introducción y en a quién sigue la línea, se volvió al esquema (`docs/ESQUEMA_v4.md`) y el v4 se escribió entero desde ahí.

## Pasada 1. La línea, sobre el primer PDF del v4

PDF `pdf_v4_a/paper/paper_v4.pdf`, corrida [40772514563](https://github.com/gbibbo/claude-skills/actions/runs/40772514563).

| Lugar | Qué sabe el lector y qué espera | Dónde se perdió | Por qué pasó | Qué se hace |
| --- | --- | --- | --- | --- |
| Resumen, 1 | Que en un benchmark en una casa los detectores apenas superan a responder siempre «speech». Espera saber por qué | «whether or not TV speech counts as speech» lo frena. La voz de la TV es voz, y todavía no sabe por qué alguien no la contaría | El porqué (algunas aplicaciones la ignoran) llega en la oración siguiente. Además «counts as speech» dice una tautología, lo que cambia es si cuenta como positiva | Una primera oración con el contexto (en una casa parte de la voz es de la TV y algunas aplicaciones la ignoran), y la observación después, con «counts as positive» |
| Resumen, 5 | Que los etiquetadores tienen AUROC alto | Tiene que deducir solo que eso descarta la primera causa | Falta el paso que une la cifra con la causa | «The scores of the four AudioSet taggers carry the evidence, ranking…» |
| Resumen, 6 | Que el umbral por defecto cuesta 18 y 19 puntos | ¿Contra qué? | Falta el referente de la pérdida | «below their best threshold» |
| Intro 1 | La observación y sus cifras | «It reported … AUROC» queda colgado, porque nada dice qué mostró el AUROC. «each detector with scores» supone que sabe cuáles tienen puntaje | Una cifra presentada sin uso, y una referencia hacia adelante | El párrafo 2 dice que un AUROC con la TV como negativa sigue mezclando la primera y la tercera causa. «each detector that outputs a score» |
| Intro 2 | Tres causas y sus remedios. Espera cómo separarlas | Nada | | |
| Intro 3 | Los grupos y las etiquetas | La primera oración promete que el corpus separa las tres causas y el párrafo muestra solo cómo aísla la primera | Falta el paso para la tercera | Agregar que las dos etiquetas difieren solo en los fragmentos solo TV, así que ahí está todo error que dependa de cómo se cuenta la TV |
| RQ1 a RQ3 | Las tres preguntas con su huella | Nada | | |
| Trabajo relacionado, RQ1 | Que los etiquetadores podrían ordenar mejor | El «therefore» de la última oración no se sigue de Koenecke ni del mAP | Conector que no es una inferencia | Sale el «therefore» |
| Trabajo relacionado, RQ2 | | «A threshold that suits one set of recordings need not suit another» no le dice nada a un lector de ICASSP | Verdad obvia como apertura | Abrir con el mecanismo que estudió Saerens (las probabilidades a priori mueven el mejor umbral) |
| Método, abordaje | | «Each question has its own measure» es una apertura vacía | Oración que no afirma nada | Sale, el párrafo abre con la primera necesidad |
| Método, datos | | «split into the 58 recording segments» remite hacia atrás con un artículo definido raro | Redacción | «split into 58 continuous recording segments» |
| Resultados RQ1 | La línea se sigue. El final dice a quién sigue RQ2 | Nada | | |
| Resultados RQ2, 2 | | Salta de las pérdidas a sus causas sin aviso | Falta la bisagra | «The three losses have different causes.» |
| Resultados RQ3, 3 | | No sabe por qué ahora se mira la otra etiqueta | Falta la bisagra del cambio de etiqueta | Abrir con la objeción que contesta, que una aplicación que pueda contar la TV como voz use la otra etiqueta |
| Conclusión 1 | | «put all eight detectors near the answer "speech"» es impreciso. Los que dan decisiones quedan por debajo | Oración inexacta | «No detector's F1 exceeded by more than 0.055…» |

**Imagen al final de cada sección.**
- **Resumen.** Los detectores apenas superan a la respuesta trivial, los etiquetadores tienen la evidencia y lo que les cuesta es el umbral y la TV. Sale, pero con dos pasos que el lector pone solo.
- **Introducción.** El F1 bajo tiene tres causas posibles y los grupos del corpus permiten medir cada una.
- **Trabajo relacionado.** Nadie midió esto, los etiquetadores podrían ordenar mejor, el F1 favorece responder siempre «speech» y separar la TV pide un modelo aparte.
- **Método.** Qué se mide para cada pregunta, sobre qué fragmentos y con qué detectores.
- **Resultados.** Los etiquetadores ordenan bien, pierden por el umbral y recuperan con el transferido, y lo que queda es TV.
- **Conclusión.** Las respuestas y dos controles.

**Reflexión.** La línea del v4 se sigue sin volver atrás en el cuerpo. Los problemas son bisagras que faltan (RQ2, RQ3, intro 3) y dos aperturas vacías, y se arreglan en el lugar. Ninguno pide volver al esquema. El resumen tiene el defecto del v3 en menor grado, porque la observación necesita un contexto que llega después.

## Pasada 2. Lo que el lector tiene

PDF `pdf_v4_b/paper/paper_v4.pdf`, corrida [40773366131](https://github.com/gbibbo/claude-skills/actions/runs/40773366131). La pregunta es si algo se usa antes de que el lector lo tenga, si se le explica algo que ya sabe y si un concepto tiene dos nombres o un nombre dos conceptos.

| Lugar | Qué encuentra el lector | Por qué pasó | Qué se hace |
| --- | --- | --- | --- |
| Resumen, 1 | «a detector» sin decir de qué | Se cortó «speech» al reordenar | «a speech detector receives live speech from the people present and speech from a television (TV)», que además presenta «live speech» antes de usarlo |
| Resumen, 5 | «live-speech clips», término del cuerpo | El resumen usa un término que solo define el cuerpo | «clips with live speech» |
| Resumen, 6 | «other sessions of the home» | «session» sin glosa | «other recording sessions» |
| Intro 1 | «CHiME-Home, 4-s recordings» | «recording» nombra después las sesiones y los segmentos continuos. Un nombre para dos cosas | «a corpus of 4-s clips» |
| Intro 1 y trabajo relacionado | En el trabajo relacionado aparecen PANNs, AST y Silero VAD sin que el lector sepa que son tres de los ocho | Los ocho detectores se presentan recién en el método | La intro dice cuántos hay de cada familia, y el trabajo relacionado presenta a los cuatro etiquetadores y a Silero VAD como tales |
| Trabajo relacionado, RQ2, 1 | «The best threshold of a classifier moves with the class priors» | «best threshold» ya nombra el umbral que maximiza BA en los mismos fragmentos. Un nombre para dos cosas | «A classifier's posteriors, and with them the threshold it needs, change with the class priors» |
| Método, detectores | «every frame inside a transcribed segment» | «segment» nombra los segmentos continuos de grabación | «inside a stretch that Whisper transcribes», como en la intro |
| Resultados RQ1, 2 y 3 | «a clip rule», «another clip rule» | El método llama a lo mismo «pooled by their maximum» | «pooling» en los dos lugares |
| Resultados RQ3, 2 | «Telling live from reproduced speech» | Sinónimo nuevo de «TV speech» | «live speech from TV speech» |
| Resultados RQ3, 3 | «TV voices», «TV audio without voices», «voices from any source» | Tercer nombre para la voz de la TV | «TV speech», «TV audio without speech», «speech from any source» |

Nada se le explica al lector de ICASSP que ya sepa, salvo la cláusula de que BA da 50 % a responder siempre «speech», que queda porque justifica cambiar de métrica.

**Reflexión.** Los dos choques de nombres («best threshold», «segment» y «recording») salen de palabras comunes que el artículo convirtió en términos. Un término reservado no se puede usar en su sentido corriente en otro lugar. Los sinónimos de RQ3 salen de querer distinguir la voz de la TV del resto del audio de la TV, y se resuelven con el par «TV speech» y «TV audio without speech».

## Pasada 3. Cada oración en serio

PDF `pdf_v4_c/paper/paper_v4.pdf`, corrida [40773992410](https://github.com/gbibbo/claude-skills/actions/runs/40773992410). Cada oración leída sola y al pie de la letra, como un experto que no le perdona nada al texto. Van solo las que fallan.

| Lugar | Oración (comienzo) | Qué le pasa al experto | Por qué | Qué se hace |
| --- | --- | --- | --- | --- |
| Resumen, 1 | «…and speech from a television (TV), which some applications must ignore» | «which» puede ser la televisión | Pronombre ambiguo | «and some applications must respond only to the former» |
| Resumen, 2 | «the best F1 of eight off-the-shelf speech detectors» | ¿El mejor de los ocho o el mejor de cada uno? | Cuantificador ambiguo | «the highest F1 among eight…» |
| Resumen, 6 | «one because the benchmark rescaled its scores» | Tiene que releer para ver que «one» es uno de los dos etiquetadores | Elipsis | «for one of them because…» |
| Resumen, 8 y Conclusión 2 | «clips whose label does not depend on what counts as speech» | Leído al pie de la letra, la voz siempre cuenta como voz | Casi tautología, la misma que la skill registra para el v2 | «on which sources of speech count as positive» |
| Intro 1, 2 | «…comes from a television (TV), which some applications must ignore» | El mismo «which» ambiguo | Pronombre ambiguo | «and some applications must ignore that part while others need not» |
| Intro 1, 3 | «A public benchmark ran eight such detectors, two VADs, … and scored them twice, once with TV counted as speech and once without» | Una oración con el benchmark, la composición, el corpus con su glosa y las dos convenciones. «TV counted as speech» dice que la fuente TV cuenta como voz, cuando lo que cambia es si cuenta como positiva | Demasiadas ideas y una tautología | Dos oraciones. «It scored them under two conventions, counting TV as positive in one and as negative in the other» |
| Intro 1, 6 | «…and 0.972 is also the highest F1 that each detector that outputs a score reaches» | «that … that» obliga a releer | Armado | «which is also the highest F1 of each detector that outputs a score» |
| Intro 1, 7 | «Without TV, the best detector reaches 0.861» | «Without TV» puede leerse como fragmentos sin TV | Atajo | «With TV counted as negative» |
| Intro 3, 1 | «CHiME-Home makes the three causes separable» | Promete más de lo que el artículo hace con Silero VAD, cuyo ordenamiento no se puede medir con precisión | Afirmación más fuerte que el resultado | «lets the three causes be measured apart» |
| RQ2 | «how much BA does each detector lose at the default threshold» | Tres detectores no tienen umbral | Cuantificador | «each detector that outputs a score» |
| Trabajo relacionado, RQ1, 1 | «How well the scores … separate speech … in a home has been measured only indirectly» | Falso tal como está, el benchmark lo midió en una casa por etiqueta | Falta el alcance | «Outside the benchmark, … is known only indirectly» |
| Resultados RQ1, 1 | «Fig. 1 shows, for each group, the share of clips that each detector answers "speech"» | ¿En qué umbral? | Falta la condición | «at its best threshold» |
| Resultados RQ1, 3 | «so little of their error comes from ranking» | Los etiquetadores todavía pierden de 10 a 17 % de la voz en vivo en su mejor umbral. Que eso no venga del ordenamiento es una inferencia más fuerte que el dato | Afirmación más fuerte que el dato | «so missing evidence of live speech explains little of their errors», la fuerza del v3 |
| Resultados RQ2, 1 | «A misplaced threshold … lowers BA at the default threshold below BA at the best threshold» | Siempre es así, porque el mejor umbral maximiza la BA | Tautología. La huella es «muy por debajo, con el AUROC alto» | «shows as a BA at the default threshold well below that at the best threshold, with a high AUROC» |

**Reflexión.** Ningún problema de esta pasada está en el orden. Son pronombres, cuantificadores y alcances, que la pasada 1 no podía ver porque leía la línea y no la letra. Dos de ellos (el «which» de la TV y el «what counts as speech») estaban en el resumen y en la introducción a la vez, porque se escribieron con la misma frase en la cabeza.

## Pasada 4. El revisor apurado

PDF `pdf_v4_d/paper/paper_v4.pdf`, corrida [40774679059](https://github.com/gbibbo/claude-skills/actions/runs/40774679059). Se leyeron solo el título, el resumen, la introducción, la tabla, la figura y la conclusión.

| Lugar | Qué se lleva el revisor | Dónde se pierde | Por qué | Qué se hace |
| --- | --- | --- | --- | --- |
| Título | El tema y la pregunta | Nada | | Queda el del v3. Nombra la pregunta, y un título con la respuesta valdría solo para los etiquetadores |
| Resumen | La observación, la pregunta, el método, tres hallazgos y un control | Son 233 palabras y ocho oraciones largas. Un revisor apurado lee las dos primeras y salta | Las pasadas 1 a 3 agregaron precisión oración por oración y nadie miró el total | Pasada 5 |
| Introducción | Problema, por qué importa, cómo se separan las causas y tres preguntas | Nada que lo haga volver atrás | | |
| Tabla 1 y Figura 1 | Los títulos dicen la conclusión y las leyendas definen cada columna y cada grupo | Nada | | |
| Conclusión | Una respuesta por pregunta y dos controles | La primera oración («the errors … come from different places») no dice cuál es la respuesta de conjunto. El revisor tiene que armarla con tres oraciones de cifras | Falta la oración que el resumen y la historia sí tienen | Una oración que diga que, para los etiquetadores, el F1 bajo viene del umbral y de la voz de la TV y no de falta de evidencia |

**¿Suena a un colega?** Sí en la introducción y en los resultados. Las cifras van con su referente y la fuerza de cada afirmación está en el verbo. El resumen suena a informe por el largo, no por el registro.

## Pasada 5. El largo

Mismo PDF. Con la aproximación a dos columnas, el cuerpo termina unas 13 líneas dentro de la página 5. El del v3 terminaba en la página 4 con unas 25 líneas libres, y el v4 tiene unas 280 palabras más. Las agregaron las bisagras y precisiones de las pasadas 1 a 3. El contenido no se toca, así que solo se recorta prosa que repite.

| Qué se recorta | Por qué no mueve el argumento |
| --- | --- |
| Resumen, de 233 a 186 palabras. La oración de contexto sale y su contenido (que algunas aplicaciones ignoran la voz de la TV) pasa a una cláusula de la oración de la pregunta. La observación pierde «whether TV speech counts as positive or not», porque la cifra vale para las dos etiquetas. Con eso desaparece también el problema de la pasada 1, porque la observación ya no menciona la TV antes de que se diga por qué importa | Cláusulas secundarias. Queda un hallazgo por oración |
| La última oración de RQ3 («If they do fall there…») | La huella de RQ3 se dice al abrir 4.3 |
| RQ1 pasa a una pregunta con sus dos ramas | La oración de la huella repetía la pregunta |
| El abordaje deja de repetir para qué sirve el AUROC entre grupos y dice en una oración qué mide cada pregunta | Lo dijo la introducción |
| La primera oración del trabajo relacionado de RQ3 | Repetía que algunas aplicaciones ignoran parte de la voz |
| Intro 1, las dos oraciones de cifras del F1 se aprietan | Redundancia |

Se agrega la oración de respuesta de conjunto en la conclusión (pasada 4), reemplazando a la que no decía nada.

### Lo que hizo falta además, compilando

El primer recorte (corrida [40775572032](https://github.com/gbibbo/claude-skills/actions/runs/40775572032)) dejó 6 líneas en la página 5, y el segundo ([40776020743](https://github.com/gbibbo/claude-skills/actions/runs/40776020743)) dejó 4. Se recortó además lo que repetía o ilustraba sin informar, y la figura pasó a 0,86 del ancho de columna, que se sigue leyendo en la imagen de página.
- «The threshold does not explain all the errors of the taggers, however» se volvió un «however» dentro de la oración siguiente.
- La oración del umbral por defecto en RQ2 de la introducción salió, porque la dice 4.2 al abrir.
- La primera oración del trabajo relacionado de RQ2 quedó en el mecanismo, en 13 palabras.
- Los dos ejemplos de clases de AudioSet salieron. Queda «the ten AudioSet classes of speech and singing».
- De Dinkel et al. quedó que lo probaron en grabaciones reales y salió «as well as on clean and noisy speech». Es una descripción de un trabajo citado y no una cifra, pero se le avisa a Gabriel en la revisión.

Con la corrida [40777027442](https://github.com/gbibbo/claude-skills/actions/runs/40777027442) el cuerpo terminó en la página 4 y las referencias empezaron en la 5.

## Lectura de control, de corrido

PDF `pdf_v4_h/paper/paper_v4.pdf`. Una lectura entera sin pregunta fija, para ver si los recortes rompieron algo. Encontró cinco cosas, todas causadas por el recorte.

| Lugar | Qué le pasa al lector | Qué se hace |
| --- | --- | --- |
| Resumen, 1 | «On a public benchmark in a family home» suena a un benchmark que está en una casa | Vuelve «recorded» |
| Resumen, 6 | «one of them through the benchmark's rescaling» no dice qué se reescaló | «because the benchmark rescaled its scores» |
| Resumen, 8 | «which speech counts» es críptico | «which speech counts as positive» |
| Intro 2, última | «an AUROC with TV counted as negative, which leaves the threshold out» obliga a buscar a qué va «which» | Dos oraciones otra vez, más cortas |
| Método, abordaje | «RQ1 compares…», una pregunta no compara | «For RQ1 we compare…» |
| Resultados RQ3, última | «scores …, which the live-speech label counts as false alarms» atribuye a los puntajes lo que es de los fragmentos | Dos oraciones otra vez |

Para pagar esas palabras salió de la respuesta a RQ1 «The ranking of Silero VAD cannot be measured precisely in this pipeline», que repetía lo dicho dos oraciones antes en 4.1.

Segunda lectura de control sobre `pdf_v4_i/paper/paper_v4.pdf`, corrida [40777656197](https://github.com/gbibbo/claude-skills/actions/runs/40777656197). Leído entero de corrido, no hubo lugar donde volver atrás ni oración que no se entendiera o no se creyera. Quedan las debilidades que dice `docs/REVISION_v4.md`. El cuerpo termina en la página 4. Todos los números y todas las citas del v3 están en el v4 (comparación automática del `.tex`). Los únicos números nuevos son 0,055, la diferencia entre 0,861 y 0,806, y el «18» del resumen, que redondea el 18,0 del cuerpo.
