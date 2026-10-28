# Lectura literal del v3

Hecha el 28 de octubre de 2026 sobre `paper/paper_v3.tex` final, con la sección «Cada oración se toma en serio» de la skill y los comentarios de Gabriel sobre el v2 (`docs/COMENTARIOS_GB_v2.md`). Cada oración se leyó sola y al pie de la letra, como un revisor de ICASSP que no le perdona nada al texto, con las ocho preguntas de la skill (verdad tal como está escrita, referentes ya presentados, qué aprende el experto, una palabra con dos sentidos, metáfora, supuesto no establecido, tautología, cantidad de ideas). No hay LaTeX en esta máquina, así que la lectura se hizo sobre el texto plano que escribe `tools/estimar_paginas.py` (`tools/salida/texto_v3.txt`) y hay que repetirla sobre el PDF.

Actualizada el mismo día después de la revisión del primer borrador del v3 (`compilar/docs/REVISION_v3.md` del scratchpad), que marcó ocho defectos de prosa y uno menor. Cada oración tocada se volvió a leer al pie de la letra, y esa relectura encontró tres defectos más que también se corrigieron («The four AudioSet taggers», «the people present, which we call live speech» y un «thus» que no se seguía). La sección «Segunda ronda» dice qué cambió por cada punto.

El contenido es el del v2. Quedan los mismos datos, cifras, tabla, figura, tres preguntas y párrafo del pipeline. Ningún número se agregó. Dos datos del método pasaron a la introducción, qué informó el benchmark y que los detectores con puntaje alcanzan su mejor F1 respondiendo siempre «speech». La repetición de «87 to 91%» salió de RQ3 porque ya está en el cierre de RQ2. El resumen ya no nombra los tipos de detector ni da el valor del umbral por defecto ni el AUROC más alto, que están en el cuerpo.

## Título

«Why Off-the-Shelf Speech Detectors Err in a Home with a Television»
- **Al pie de la letra.** El artículo explica por qué se equivocan los detectores listos para usar en una casa con televisión.
- **Por qué resiste.** Nombra el objeto y la pregunta en once palabras, con forma propia. El del v2 y del primer v3 («Ranking, Decision Rule or Definition of Speech? Locating…») copiaba la forma del título de ERC-LM y tenía veinte. «Err» no supone nada que el artículo no muestre, porque el mejor F1 con la etiqueta de voz en vivo es 0,861.

## Resumen, oración por oración

1. «In a home, a speech detector's errors can come from its scores, its threshold or a label that counts television (TV) speech as non-speech, and one accuracy figure mixes the three.»
   - **Al pie de la letra.** En una casa, los errores de un detector de voz pueden nacer en sus puntajes, en su umbral o en una etiqueta que cuenta la voz de la televisión como no voz, y una sola cifra de exactitud mezcla las tres fuentes.
   - **Por qué resiste.** El alcance está escrito («can»), así que no afirma nada de todas las grabaciones domésticas, que era la falla de la primera oración del v2. Nombra la detección desde el principio. La tercera fuente dice cuál es la convención en juego en lugar de usarla sin presentar («when TV counts as speech»). Lo que el experto no sabía es que la etiqueta es una fuente de error que se puede separar de las otras dos. Queda una debilidad. «its scores» es genérico, y el sentido preciso llega en la tercera oración.

2. «To separate them, we reanalyse a public benchmark's per-clip decisions for eight off-the-shelf detectors on CHiME-Home, whose annotation separates live speech from TV.»
   - **Al pie de la letra.** Para separar las tres fuentes se reanalizan las decisiones por fragmento que un benchmark público obtuvo de ocho detectores listos para usar, sobre un corpus que anota aparte la voz en vivo y la TV.
   - **Por qué resiste.** «To separate them» dice el propósito y no promete que se logre para cada detector. «Reanalyse» y «per-clip decisions» dicen que los detectores los corrió el benchmark. La anotación doble va en la misma oración porque es lo que permite la separación. «live speech» se entiende por el contraste con TV. Salió la lista de tipos de detector, que está en el cuerpo.

3. «Four of them, AudioSet taggers, rank live-speech clips above clips without live speech or TV at an AUROC of at least 0.934.»
   - **Al pie de la letra.** Cuatro de los ocho, que son etiquetadores de AudioSet, ponen los fragmentos con voz en vivo por encima de los que no tienen voz en vivo ni TV, con un AUROC de 0,934 o más.
   - **Por qué resiste.** Dice en la misma oración contra qué fragmentos se ordena, que era lo que le faltaba a «Against clips with neither». «Four of them» presenta a los etiquetadores, que «The four AudioSet taggers» suponía conocidos. «at least 0.934» es una sola cifra, el peor de los cuatro, y no «up to», que informaba el mejor.

4. «With TV as non-speech, the default threshold costs two taggers and Silero VAD 12 to 19 points of balanced accuracy against the best threshold.»
   - **Al pie de la letra.** Con la TV como negativa, el umbral por defecto les cuesta de 12 a 19 puntos de BA respecto del mejor umbral a dos etiquetadores y a Silero VAD.
   - **Por qué resiste.** Dice bajo qué etiqueta, contra qué se pierde y cuáles son los tres detectores. Ya no carga la causa del pipeline, que pasó a la oración siguiente. El valor 0,5 salió del resumen porque un lector de ICASSP sabe cuál es el umbral por defecto de una probabilidad. Queda una debilidad. «the best threshold» no lleva «on the same clips», y el cuerpo lo dice.

5. «Two losses come from a rescaling in the benchmark pipeline, and a threshold from other sessions of the home recovers nearly all the taggers' loss.»
   - **Al pie de la letra.** Dos de las tres pérdidas las causa un cambio de escala en el pipeline del benchmark, y un umbral elegido en otras sesiones de la misma casa devuelve casi toda la pérdida de los dos etiquetadores.
   - **Por qué resiste.** La causa del pipeline tiene su propia cláusula y es lo que importa para la pregunta del umbral, que la pérdida no es del detector. «nearly all» es exacto (19,2 de 19,2 puntos para E-PANNs y 17,5 de 18,0 para AST). No dice nada de Silero VAD, cuya ganancia tiene un intervalo que incluye el cero. Queda una debilidad. No dice cuáles son las dos pérdidas del pipeline, que el cuerpo dice.

6. «At the best threshold, nearly all the taggers' false alarms are TV-only clips, which no detector separates well from live-speech clips (AUROC ≤ 0.71).»
   - **Al pie de la letra.** En el mejor umbral casi todas las falsas alarmas de los etiquetadores son fragmentos con TV y sin voz en vivo, y ningún detector los separa bien de los de voz en vivo, con un AUROC de 0,71 como máximo.
   - **Por qué resiste.** Dice en qué umbral se cuentan las falsas alarmas. El orden es el directo, sujeto y verbo juntos, y no la construcción retorcida «which no detector ranks below live-speech clips with an AUROC above 0.71». «separates well» negado con la cifra al lado no se contradice, que era la falla del v2 («separates … with an AUROC above 0.71»). «TV-only clips» se entiende solo.

7. «Before comparing detectors, measure ranking on clips whose label does not depend on what counts as speech, and report the rest separately.»
   - **Al pie de la letra.** Antes de comparar detectores, medir el ordenamiento entre fragmentos cuya etiqueta no cambia con la definición de voz, y dar aparte los demás.
   - **Por qué resiste.** El v2 cerraba con elegir umbrales en sesiones separadas, que es práctica de manual. Esta instrucción sale del diseño del artículo, tiene su momento y se puede aplicar a otro corpus con una fuente ambigua de voz.

## Introducción, oración por oración

### Primer párrafo, el problema

8. «Pretrained voice activity detectors (VADs), speech recognisers and audio taggers can all serve as speech detectors without retraining, a recogniser through the stretches it transcribes and a tagger through its speech classes.»
   - **Al pie de la letra.** Tres tipos de modelos con pesos públicos se pueden usar como detectores de voz sin reentrenarlos, y la oración dice cómo se vuelve detector cada uno.
   - **Por qué resiste.** Reemplaza «Off-the-shelf speech detectors come from three families», una taxonomía inventada. Dice qué modelos se usan y cómo, que es lo que el lector no puede adivinar del reconocedor. Queda una debilidad. Presenta el objeto y no le enseña al experto nada nuevo, pero fija a qué se llama detector en el resto.

9. «In a home, the speech they receive can be live speech from the people present or speech from a television (TV), and some applications must ignore TV speech while others need not.»
   - **Al pie de la letra.** En una casa, la voz que reciben puede venir de las personas presentes o de una televisión, y unas aplicaciones tienen que ignorar la de la televisión y otras no.
   - **Por qué resiste.** Es el problema que pide el corpus, y va antes del corpus. En el primer v3 la introducción saltaba a CHiME-Home sin decir por qué importa la televisión. «can be» acota la afirmación a lo que es cierto en cualquier casa. Define «live speech» sin ambigüedad. La versión intermedia («from the people present, which we call live speech») dejaba que «which» remitiera a las personas. Lo que depende de la aplicación es si la voz de la TV se ignora, y no si es voz, que era la tautología del v2.

10. «CHiME-Home, 4-s clips recorded in the lounge of a family home, marks live speech and TV as separate sources.»
    - **Al pie de la letra.** El corpus, con su glosa, marca la voz en vivo y la TV como fuentes distintas.
    - **Por qué resiste.** Es un hecho del corpus, y el lector ya sabe por qué esa separación importa.

11. «Its clips can therefore be scored against a live-speech label, positive for clips with live speech, or a live-or-TV label, positive also for clips with TV.»
    - **Al pie de la letra.** Por la anotación separada, los mismos fragmentos se pueden evaluar con dos etiquetas, que la oración define.
    - **Por qué resiste.** El «therefore» se sigue de la oración anterior. Las dos convenciones se definen antes de usarse. La cláusula sobre la aplicación salió porque ya está en la oración 9.

12. «A public benchmark ran eight such detectors on 1946 of these clips and reported, under both labels, the area under the ROC curve (AUROC) and F1 at the threshold that maximises it.»
    - **Al pie de la letra.** Un benchmark público corrió ocho de esos detectores sobre 1946 fragmentos y publicó, para las dos etiquetas, AUROC y el F1 en el umbral que lo maximiza.
    - **Por qué resiste.** Dice lo que hizo el benchmark con su alcance, y por eso la objeción del trabajo relacionado («the benchmark that did») ya tiene referente. AUROC se expande sin definirse. «the threshold that maximises it» evita llamar «best threshold» al umbral de F1, porque en el resto «best threshold» es el que maximiza BA.

13. «Under the live-or-TV label, with 94.5% of the clips positive, answering "speech" to every clip already gives an F1 of 0.972, which is also the highest F1 that each detector with scores reaches.»
    - **Al pie de la letra.** Con 94,5 % de positivos, responder «speech» a todo ya da un F1 de 0,972, y ese es también el F1 más alto de cada detector que da puntajes.
    - **Por qué resiste.** «already» presenta el 0,972 como la aritmética conocida de esa prevalencia, y no como hallazgo. Lo que agrega es un hecho del material, que los cinco detectores con puntaje alcanzan su mejor F1 justamente así. Sale «the constant answer», un nombre inventado. «each» evita leer «every» como el máximo entre detectores.

14. «Under the live-speech label the highest F1 of any detector is 0.861, against 0.806 for the same answer.»
    - **Al pie de la letra.** Con la etiqueta de voz en vivo, el mejor F1 entre los ocho es 0,861 y el de responder siempre «speech» es 0,806.
    - **Por qué resiste.** Cada cifra dice qué es y con qué se compara, y muestra que los detectores se equivocan, que es el supuesto de la oración siguiente.

15. «Neither F1 says whether a detector errs because its scores do not separate speech from other sounds, because its threshold does not match their scale, or because its scores rise with TV speech, which the live-speech label counts as negative.»
    - **Al pie de la letra.** Ninguno de los dos valores de F1 dice si un detector se equivoca porque sus puntajes no separan la voz, porque su umbral no corresponde a la escala de esos puntajes o porque sus puntajes suben con la voz de la TV, que la etiqueta de voz en vivo cuenta como negativa.
    - **Por qué resiste.** La tercera rama dice la idea directamente. En el primer v3 era «because the label counts as speech something other than what raises them», que no se leía de corrido y escondía que la etiqueta y los puntajes responden a fuentes distintas. «Neither F1» remite a los dos valores recién dados, y «errs» no supone nada que no se haya mostrado.

16. «Each cause calls for a different remedy, another detector or in-domain training data, a threshold set on labelled recordings of the environment, or information about the source of the speech.»
    - **Al pie de la letra.** Cada causa pide un remedio distinto, en el mismo orden.
    - **Por qué resiste.** Es lo transferible, qué haría distinto un investigador según la causa. «labelled recordings of the environment» reemplaza «a few labelled recordings», que era falso para un umbral que se elige con seis sesiones.

### Segundo párrafo, las partes

17. «The three causes enter at different points between a clip and the error count, and each would produce a different pattern in the results.»
    - **Al pie de la letra.** Entre el fragmento y el conteo de errores hay puntos distintos donde entra cada causa, y cada una produciría resultados distintos.
    - **Por qué resiste.** Reemplaza «The three causes act at successive stages of a clip-level decision, and each leaves its own trace in the measures», falsa para la definición, que no es una etapa del detector, y metafórica en «trace». «would produce» es condicional, y los tres puntos se dicen en las oraciones siguientes.

18. «A detector maps a clip to a speech score, or directly to a decision.»
    - **Al pie de la letra.** El detector da un puntaje o una decisión por fragmento.
    - **Por qué resiste.** Incluye a los tres detectores que dan decisiones, que el v2 dejaba afuera.

19. «How well its scores order clips with speech above clips without it is its ranking, which AUROC measures.»
    - **Al pie de la letra.** Define el ordenamiento por lo que hace el puntaje y dice qué medida lo mide.
    - **Por qué resiste.** Es un término del artículo, marcado al definirse, y no explica el AUROC.

20. «Its decision rule compares the score with a threshold and answers "speech" or "no speech".»
    - **Al pie de la letra.** Define la regla de decisión por lo que entra y lo que sale.
    - **Por qué resiste.** Es un término del artículo, con las respuestas del sistema entre comillas.

21. «The evaluation compares that answer with a label, whose definition of speech fixes which answers are errors.»
    - **Al pie de la letra.** La evaluación compara la respuesta con una etiqueta, y lo que la etiqueta cuenta como voz decide qué es error.
    - **Por qué resiste.** Sin «Finally», que en el v2 seguía la secuencia como si evaluar fuera el último paso del detector.

22. «Ranking and decision rule belong to the detector, the definition to the evaluation.»
    - **Al pie de la letra.** Dos de las partes son del detector y una de la evaluación.
    - **Por qué resiste.** Dice la descomposición como es, sin forzarla al armado de ERC-LM.

23. «Scores without evidence of speech give a low AUROC even between clips whose label does not depend on how TV is counted.»
    - **Al pie de la letra.** Si los puntajes no tienen evidencia de voz, el AUROC es bajo aun entre fragmentos cuya etiqueta no cambia con la TV.
    - **Por qué resiste.** La causa y la medida son cosas distintas, así que no es la tautología del v2 («A poor ranking lowers AUROC»). Lo informativo está en «even between clips whose label does not depend on how TV is counted», que es la prueba de RQ1.

24. «A misplaced threshold shows as a balanced accuracy (BA) at the default threshold of 0.5 well below that of the best threshold on the same clips, together with a high AUROC.»
    - **Al pie de la letra.** La huella de un umbral mal puesto es una BA en 0,5 muy por debajo de la BA del mejor umbral sobre los mismos fragmentos, con el AUROC alto.
    - **Por qué resiste.** Dice solo la huella que usa RQ2. En el primer v3 era «lowers BA below that of the best threshold … and does not affect AUROC», una tautología (el mejor umbral maximiza BA por definición) seguida de algo que un lector de ICASSP sabe. Define «best threshold» en su primer uso.

25. «A label that counts TV speech as negative, applied to scores that rise with speech from any source, concentrates the false alarms on clips with TV but no live speech.»
    - **Al pie de la letra.** Si la etiqueta cuenta la voz de la TV como negativa y el puntaje sube con la voz de cualquier fuente, las falsas alarmas caen en los fragmentos con TV y sin voz en vivo.
    - **Por qué resiste.** Dice la condición bajo la que ocurre. Reemplaza «A definition that the detector cannot follow», que personificaba al detector.

### Tercer párrafo, cómo se ubica la respuesta

26. «The two annotations split the clips into live-speech clips, which contain live speech with or without TV, TV-only clips, with TV but no live speech, and background clips, with neither.»
    - **Al pie de la letra.** Define los tres grupos por las dos anotaciones.
    - **Por qué resiste.** «with or without TV» dice lo que el v2 callaba, que un fragmento de voz en vivo puede tener TV.

27. «Live-speech and background clips carry the same label under both definitions, so AUROC between them measures ranking free of the definition.»
    - **Al pie de la letra.** Esos dos grupos tienen la misma etiqueta con las dos definiciones, así que el AUROC entre ellos mide el ordenamiento sin efecto de la definición.
    - **Por qué resiste.** El «so» es una inferencia válida. Es el control del que depende RQ1, dicho una sola vez.

28. «We compute these measures from the per-clip decisions that the benchmark stored, without rerunning the detectors.»
    - **Al pie de la letra.** Las medidas salen de las decisiones guardadas, sin volver a correr nada.
    - **Por qué resiste.** Dice qué se hizo y qué no, y por qué algunas causas quedan como conjetura más adelante.

### Las preguntas

29. «RQ1 (ranking). Do the detectors' scores rank live-speech clips above background clips, or do they carry little evidence of live speech in this home?»
    - **Al pie de la letra.** Pregunta de dos ramas sobre los puntajes.
    - **Por qué resiste.** Nombra las dos ramas sin suponer fallas. El v2 seguía con «A high AUROC places the failures in…» y «a low one calls for a different detector», que los resultados contradecían para el WebRTC VAD.

30. «RQ2 (decision rule). Under the live-speech label, how much BA does each detector lose at the default threshold of 0.5 relative to the best threshold on the same clips, and does a transferred threshold, chosen on the other recording sessions of the home, recover the loss?»
    - **Al pie de la letra.** Cuánta BA se pierde en 0,5 contra el mejor umbral, y si un umbral elegido en las otras sesiones la recupera.
    - **Por qué resiste.** Dice bajo qué etiqueta, qué se compara y con qué, y define el umbral transferido donde aparece.

31. «RQ3 (definition). At the best threshold, do the false alarms under the live-speech label fall on TV-only clips, and does any detector rank live-speech clips above TV-only clips well enough for a threshold to separate them?»
    - **Al pie de la letra.** Si las falsas alarmas caen en los fragmentos solo con TV, y si algún detector ordena la voz en vivo por encima de ellos lo bastante como para que un umbral los separe.
    - **Por qué resiste.** «false alarms» reemplaza «errors», porque los errores sobre fragmentos solo con TV bajo la etiqueta de voz en vivo son falsas alarmas.

## Segunda ronda, qué cambió por cada punto de la revisión

| Punto | Antes | Después | Por qué |
| --- | --- | --- | --- |
| 1, título | «Ranking, Decision Rule or Definition of Speech? Locating the Errors of Off-the-Shelf Speech Detectors in a Home with a Television» | «Why Off-the-Shelf Speech Detectors Err in a Home with a Television» | Copiaba la forma del título de ERC-LM y tenía veinte palabras |
| 2, resumen | 197 palabras, «Against clips with neither», «which no detector ranks below live-speech clips with an AUROC above 0.71» y una oración con detector, pérdida, referente y causa | 170 palabras (oraciones 1 a 7 de arriba) | Salieron la lista de tipos de detector, el valor 0,5, el AUROC más alto y la glosa de Whisper, que están en el cuerpo. La causa del pipeline tiene oración propia y la exactitud queda |
| 3, introducción | Del objeto se pasaba a CHiME-Home | Oración 9, el problema de la voz de la TV, antes del corpus | El lector llegaba al corpus sin saber qué problema lo pedía |
| 4, tercera causa | «or because the label counts as speech something other than what raises them» | «or because its scores rise with TV speech, which the live-speech label counts as negative» | No se leía de corrido |
| 5, huella del umbral | «A misplaced threshold lowers balanced accuracy (BA) below that of the best threshold on the same clips and does not affect AUROC» | Oración 24. En el abordaje, «Because a misplaced threshold lowers BA but not AUROC, for RQ2 we report …» pasó a «For RQ2 we report …» | Tautología más algo sabido. El abordaje repetía lo mismo |
| 6, trabajo relacionado RQ1 | Catálogo de cómo funciona cada detector, abierto por «The eight detectors work by different mechanisms» | «Three lines of work bear on how well the scores of these detectors rank speech in uncontrolled audio, each only indirectly», seguida de los etiquetadores, Dinkel y Koenecke. El mecanismo del WebRTC VAD y de Silero VAD pasó al método («a likelihood-ratio test on Gaussian mixture models …», «a neural network of about 2 MB …») | La organización es prosa. El párrafo dice qué se sabía sobre la pregunta, no cómo funciona cada sistema. El «thus» de la última oración salió porque no se seguía del cálculo de mAP |
| 6, trabajo relacionado RQ2 | «A shift in class priors between training and deployment moves the threshold that maximises a given metric.» | «Saerens et al. adapted a classifier to new class priors by re-estimating them on unlabelled data and adjusting its posteriors.» | Abría con un hecho de manual |
| 7, Papayiannis | «such as a media-sound detector like that of Papayiannis et al. provides» | «which a media-sound detector such as that of Papayiannis et al. could provide» | No era gramatical |
| 8, controles | Tres controles, el segundo sobre revisar la escala que entrega el pipeline | Dos controles, ordenamiento entre fragmentos que no dependen de la definición y falsas alarmas sobre los que sí | Convertía un error del pipeline en lección. Ningún control de RQ2 resistía la prueba del experto sin ser de manual |
| Menor, RQ1 | «so their errors must come mainly from the decision rule or the definition» | «so missing evidence of live speech explains little of their errors» | «must» afirmaba lo que recién muestra RQ3. La nueva dice solo lo que RQ1 muestra |

## Resto del artículo, oraciones corregidas en la primera ronda

| Lugar | v2 | v3 | Por qué |
| --- | --- | --- | --- |
| Trabajo relacionado, RQ1 | «Taggers trained on such varied recordings could rank speech in domestic audio above the dedicated VADs» | «Taggers trained on the varied recordings of AudioSet could separate live speech from household sounds better than the VADs do» | «such» remitía a las grabaciones de prueba de Dinkel. «rank speech above the VADs» se leía como ordenar detectores |
| Trabajo relacionado, RQ1 | «which would appear as false alarms on non-speech audio» | «which on audio without speech would become false alarms of a detector built on Whisper» | El mecanismo de Whisper como detector ahora está solo en el método, y la oración tiene que decir de qué detector son las falsas alarmas |
| Trabajo relacionado, RQ2 | «Silero VAD recommends a threshold of 0.5, and RQ2 measures what this default costs» | «The Silero VAD documentation recommends …, which we also use as the default for the taggers» | Un detector no recomienda. RQ2 aplica 0,5 a los cinco detectores con puntaje |
| Trabajo relacionado, RQ2 | «The best threshold also depends on the metric. … F1 at its best threshold can favour the constant answer» | «For F1, Lipton et al. … so maximising F1 over the threshold can favour answering "speech" to every clip» | «best threshold» nombraba el umbral de F1 y el de BA. «the constant answer» era un nombre inventado |
| Trabajo relacionado, RQ3 | «Some applications need a definition of speech narrower than acoustic speech, and the works that pursue one add …» | «Some applications must respond to only part of the speech, and the works below add …» | «acoustic speech» era vago y «the works that pursue one» hablaba de todos los trabajos |
| Trabajo relacionado, RQ3 | «in 311 h of recordings from homes with an F1 of 0.71» | «with an F1 of 0.71 on 311 h of recordings from homes» | Se leía «homes with an F1» |
| Trabajo relacionado, RQ3 | «… the annotation that tells errors of definition apart from errors of ranking and threshold.» | «…, and the benchmark that did reported per-label figures that confound ranking with the definition.» | La objeción obvia es que el benchmark sí evaluó estos detectores en estos fragmentos. Su F1 en el mejor umbral y su AUROC no mezclan el umbral |
| Método, abordaje | «For RQ1, AUROC is computed only between live-speech and background clips, whose labels agree under both definitions.» | Sale | Repetía el control de la introducción |
| Método, abordaje | «… chosen on the other sessions of the home, which a deployment could set from a few labelled recordings» | «… which for the clips of each session maximises BA on the other six sessions» | Seis sesiones no son «a few labelled recordings» |
| Método, abordaje | «We report BA rather than F1 because, under the live-or-TV label, the F1-maximising threshold …» y «The benchmark reported F1 …» | «BA replaces F1 because it gives 50% to answering "speech" to every clip.» | Las dos cifras pasaron a la introducción, donde se presentan como sabidas |
| Método, datos | «4-s clips from a lounge shared by two adults, two children and a TV» | «recorded in a lounge used by two adults and two children and equipped with a TV» | Una TV no comparte un living |
| Método, datos | «video game or TV» | «video game or TV, which we call TV» | El artículo llama TV a una etiqueta que también incluye videojuegos |
| Método, detectores | «The WebRTC VAD and Whisper output decisions, so a clip is "speech" if any of its frames is, and with a single operating point their AUROC equals their BA.» | «Frame-level scores and decisions are pooled by their maximum …» y «… so each has a single operating point, at which its AUROC between two groups equals its BA between them.» | El «so» no se seguía. «AUROC equals BA» era falso frente a la tabla (0,628 de AUROC y 59,5 de BA en la misma fila) |
| Resultados, RQ1 | «If a detector's scores carried no evidence of speech» | «… little evidence of live speech» | Sin ninguna evidencia el AUROC sería 0,5, y la pregunta es por la voz en vivo |
| Resultados, RQ1 | «The other detectors fail in different ways.» | «The three detectors that output decisions err in different ways.» | «fail» suponía la falla, y «the other» incluía a Silero VAD |
| Resultados, RQ1 | «Whisper misses 43% …» | «Both Whisper models miss 43% …» | Son dos modelos |
| Resultados, RQ1 | «RQ1 therefore splits the detectors. The taggers' scores rank live speech above other household sounds» | «In answer to RQ1, the taggers' scores rank live-speech clips above background clips» | La TV también es un sonido de la casa |
| Resultados, RQ1 | «The WebRTC VAD and the recognisers already fail at ranking and call for a different detector» | «The WebRTC VAD and the recognisers leave no threshold to adjust, so improving them takes a different detector or clip rule» | Con un solo punto de operación no se mide el ordenamiento aparte de la regla, y el mismo párrafo decía que una regla de varios cuadros bajaría las falsas alarmas |
| Resultados, RQ2 | «… while Silero VAD answers "speech" to every clip, a BA of 50.0%.» | «Silero VAD loses 12.0 points, because at 0.5 it answers "speech" to every clip» | El cuerpo no decía la pérdida de Silero |
| Resultados, RQ2 | «No Silero clip reaches 0.75» | «No clip-level Silero score reaches 0.75» | Un fragmento no alcanza un valor, su puntaje sí |
| Resultados, RQ2 | «its best threshold is 0.05, the lowest tested» | «… the lowest above zero» | El 0 está entre los 21 umbrales |
| Resultados, RQ2 | «pooling over the whole 4-s clip lowers the score of short utterances» | «the clip-level output of E-PANNs gives short utterances a low score» | E-PANNs da una salida por fragmento |
| Resultados, RQ2 | «gains over 0.5 of … that bring both within 0.5 points» | «gains over the default threshold … within half a point» | «0.5» nombraba un umbral y una diferencia de BA |
| Resultados, RQ2 | «a threshold transferred within the home corrects it» | «the transferred threshold recovers the loss, within a wide interval for Silero VAD» | Para Silero el intervalo incluye el cero |
| Resultados, RQ2 | «Since the scores are the same under both labels, the gap lies in the 525 TV-only clips.» | «Since the two labels differ only on the 525 TV-only clips, the gap comes from them.» | La inferencia se apoya en dónde difieren las etiquetas |
| Resultados, RQ3 | «If TV caused the remaining errors» | «If the definition caused the false alarms left at the best threshold» | La causa que se prueba es la etiqueta, y «remaining» no decía después de qué |
| Resultados, RQ3 | «Counting TV as speech does not align the label with the scores either.» | «Counting TV as speech does not remove the errors on TV-only clips either.» | Metáfora |
| Resultados, RQ3 | «BA at the best threshold rises to 87 to 91%» | Sale de RQ3 | Repetía el cierre de RQ2 |
| Resultados, RQ3 | «Neither label, then, matches what the taggers respond to, which answers RQ3.» | «In answer to RQ3, the false alarms left at the best threshold fall on TV-only clips, which no threshold separates from live-speech clips.» | La oración del v2 no contestaba las dos partes de RQ3 |
| Resultados, RQ3 | «scores that follow voices from any source» | «scores that rise with voices from any source» | «follow» es la palabra de ERC-LM que acá queda como metáfora |
| Tabla, título | «The taggers rank live speech above background clips, but no detector ranks it well above TV-only clips.» | «The taggers rank live-speech clips above background clips, but no detector ranks them above TV-only clips with an AUROC above 0.71.» | Mezclaba voz y fragmentos, y «well» era un adjetivo donde hay un número |
| Tabla, nota $^\dagger$ | «Outputs decisions, so AUROC equals BA and no threshold applies.» | «Outputs decisions, so AUROC equals BA between the same two groups.» | El lector compara 0,628 con 59,5 en la misma fila y encuentra una contradicción |
| Figura, título | «At its best threshold, every detector answers …» | «Every detector answers …» y «… or at the only operating point of the WebRTC VAD and Whisper» | Tres detectores no tienen umbral |
| Conclusión | «The eight detectors fail at different stages on CHiME-Home.» | «On CHiME-Home, the errors of the eight detectors have different sources.» | «stages» es falso para la definición y «fail» suponía la falla |
| Conclusión | «separate live speech from other household sounds» | «separate live-speech clips from background clips» | La TV también es un sonido de la casa |
| Conclusión | «… recovers the loss.» | «… recovers the loss of the two taggers.» | Para Silero el intervalo incluye el cero |
| Conclusión | «no detector separates live speech from TV with an AUROC above 0.71» | «no detector ranks live-speech clips above TV-only clips with an AUROC above 0.71» | Un AUROC de 0,71 no separa, la oración se contradecía |
| Conclusión, controles | «…, set the threshold on held-out sessions, and report BA rather than F1 when most clips are positive.» | Sale (ver la segunda ronda, punto 8) | Elegir el umbral en datos separados y preferir BA a F1 con mucha prevalencia son de manual |
| Conclusión, límites | «Beyond the limits stated with each result, …» y «a clip full of speech» | «The study covers …» y «a clip with continuous speech» | Frase de relleno y palabra de la calle |

## Conteo

Salida de `scripts/control_tex.py paper/paper_v3.tex --prosa` (`tools/salida/control_tex_v3.txt`).

```
Resumen: 170 palabras
    12  ranking
     6  decision rule
    11  definition
    12  live-speech label
     7  live-or-TV label
    19  live-speech clips
    23  TV-only clips
    17  background clips
    18  best threshold
     6  transferred threshold
     9  default threshold
    12  pipeline
Ningún término prohibido en el cuerpo
Prosa sin punto y coma, dos puntos ni guiones largos
```

Prohibidos controlados. Los del v1 y el v2 (`docs/ESQUEMA_v1.md`, `docs/ESQUEMA_v2.md`) y los que salieron de la lectura literal del v2 (constant answer, families, stage, stages, successive, trace, traces, other household sounds, cannot follow, fail, fails, failure, failures, up to, a few labelled, lowest tested, stored decisions, TV clips, aggregate scores, leaves its own).

## Páginas

`scripts/paginas_pdf.py` no se pudo correr porque no hay PDF. `tools/estimar_paginas.py` (`tools/salida/paginas_estimadas_v3.txt`).

| Supuesto | v2 | v3 |
| --- | --- | --- |
| Palabras de texto corrido | 3055 | 3055 |
| Resumen | 176 | 170 |
| 9 pt, 60 líneas por columna | 6,77 columnas (3,39 páginas) | 6,82 columnas (3,41 páginas) |
| 10 pt, 54 líneas por columna | 8,22 columnas (4,11 páginas) | 8,22 columnas (4,11 páginas) |

El v3 ocupa lo mismo que el v2 en el supuesto de 10 pt y unos tres renglones más en el de 9 pt, donde sobra más de media página. Lo confirma `paginas_pdf.py` sobre el PDF.

## Lo que queda abierto

- La conclusión tiene dos controles, para RQ1 y RQ3. RQ2 queda sin control porque los que resistían la prueba del experto eran de manual o convertían el error del pipeline en lección. La skill pide uno por respuesta.
- La lectura se hizo sobre el texto plano. Hay que repetirla sobre el PDF, en especial dónde caen la tabla y la figura.
- El rótulo del eje de la figura dice «at the best threshold», que no vale para el WebRTC VAD ni para Whisper. La figura no se tocó, y la leyenda lo aclara.
- La cita del benchmark sigue como `\todo{}` (PREGUNTAS 1).
