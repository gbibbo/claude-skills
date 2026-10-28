# Lectura literal del v3

Hecha el 28 de octubre de 2026 sobre `paper/paper_v3.tex` final, con la sección «Cada oración se toma en serio» de la skill y los comentarios de Gabriel sobre el v2 (`docs/COMENTARIOS_GB_v2.md`). Cada oración se leyó sola y al pie de la letra, como un revisor de ICASSP que no le perdona nada al texto, con las ocho preguntas de la skill (verdad tal como está escrita, referentes ya presentados, qué aprende el experto, una palabra con dos sentidos, metáfora, supuesto no establecido, tautología, cantidad de ideas). No hay LaTeX en esta máquina, así que la lectura se hizo sobre el texto plano que escribe `tools/estimar_paginas.py` (`tools/salida/texto_v3.txt`) y hay que repetirla sobre el PDF.

El contenido es el del v2. Quedan los mismos datos, cifras, tabla, figura, tres preguntas y párrafo del pipeline. Ningún número se agregó. Dos datos del método pasaron a la introducción, qué informó el benchmark y que los detectores con puntaje alcanzan su mejor F1 respondiendo siempre «speech». La repetición de «87 to 91%» salió de RQ3 porque ya está en el cierre de RQ2.

## Resumen, oración por oración

1. «In a home with a television (TV), an off-the-shelf speech detector's errors can come from its scores, its threshold or a label that counts TV speech as non-speech, and one accuracy figure mixes the three.»
   - **Al pie de la letra.** En una casa con televisión, los errores de un detector listo para usar pueden nacer en sus puntajes, en su umbral o en una etiqueta que cuenta la voz de la TV como no voz, y una sola cifra de exactitud mezcla las tres fuentes.
   - **Por qué resiste.** El alcance está escrito («can», «in a home with a TV»), así que no afirma nada de todas las grabaciones domésticas, que era la falla de la primera oración del v2. Nombra la detección desde el principio. Las tres fuentes son nociones que el lector tiene, y la tercera dice cuál es la convención en juego en lugar de usarla sin presentar («when TV counts as speech»). Lo que el experto no sabía es que la etiqueta es una fuente de error que se puede separar de las otras dos. Ya no hay un «so» que no se sigue. Queda una debilidad. «its scores» es genérico, y el sentido preciso (puntajes que no separan la voz) llega en la tercera oración.

2. «To separate them, we reanalyse a public benchmark's per-clip decisions for two voice activity detectors, two Whisper recognisers whose transcriptions mark speech, and four AudioSet taggers on CHiME-Home clips annotated separately for live speech and for TV.»
   - **Al pie de la letra.** Para separar las tres fuentes se reanalizan las decisiones por fragmento que un benchmark público obtuvo de ocho detectores, nombrados por tipo, sobre fragmentos anotados aparte para voz en vivo y para TV.
   - **Por qué resiste.** «To separate them» dice el propósito y no promete que se logre para cada detector. Dice por qué un reconocedor es un detector, que el v2 no decía. «Reanalyse» y «per-clip decisions» dicen que los detectores los corrió el benchmark, sin el «stored decisions» que se leía como que nadie los corrió. La anotación doble va en la misma oración porque es lo que permite la separación. «off-the-shelf» en la oración 1 cubre que no se reentrenaron.

3. «Against clips with neither, the taggers rank live-speech clips higher, with an AUROC of 0.934 to 0.985.»
   - **Al pie de la letra.** Frente a los fragmentos sin voz en vivo ni TV, los cuatro etiquetadores ponen más alto a los que tienen voz en vivo, con un AUROC de 0,934 a 0,985.
   - **Por qué resiste.** Dice contra qué fragmentos se ordena, los que no tienen ninguna de las dos fuentes. El v2 decía «other household sounds», que es falso tal como está escrito porque la TV también es un sonido de la casa y es justamente lo que no separan. Da el rango de los cuatro y no «up to», que informaba solo el mejor. «neither» remite a «live speech and for TV», las últimas palabras de la oración anterior.

4. «With TV scored as non-speech, the default threshold of 0.5 costs two taggers and Silero VAD 12 to 19 points of balanced accuracy against the best threshold, for Silero and one tagger because the benchmark pipeline rescales their scores.»
   - **Al pie de la letra.** Con la TV como negativa, el umbral de 0,5 les cuesta de 12 a 19 puntos de BA respecto del mejor umbral a dos etiquetadores y a Silero VAD, y en Silero y en uno de los etiquetadores la causa es que el pipeline del benchmark cambia la escala de sus puntajes.
   - **Por qué resiste.** Dice bajo qué etiqueta se mide, contra qué se pierde y cuáles son los tres detectores, que eran las tres faltas del v2. La cláusula del pipeline dejó de ser un aparte y pasó a ser la causa de la pérdida, que es lo que necesita una pregunta sobre el umbral. Queda una debilidad. «the best threshold» no lleva «on the same clips», que se sacó por largo. Un lector de ICASSP lo lee como el umbral que maximiza BA sobre los fragmentos evaluados, y el cuerpo lo dice así.

5. «A threshold chosen on other recording sessions of the home recovers nearly all of the taggers' loss.»
   - **Al pie de la letra.** Un umbral elegido en otras sesiones de grabación de la misma casa devuelve casi toda la pérdida de los dos etiquetadores.
   - **Por qué resiste.** «nearly all» es exacto (19,2 de 19,2 puntos para E-PANNs y 17,5 de 18,0 para AST). No dice nada de Silero VAD, cuya ganancia tiene un intervalo que incluye el cero. El v2 decía que el umbral transferido recuperaba la pérdida de los tres.

6. «At the best threshold, nearly all the taggers' false alarms are clips with TV but no live speech, which no detector ranks below live-speech clips with an AUROC above 0.71.»
   - **Al pie de la letra.** En el mejor umbral, casi todas las falsas alarmas de los etiquetadores son fragmentos con TV y sin voz en vivo, y ningún detector ordena esos fragmentos por debajo de los de voz en vivo con un AUROC mayor que 0,71.
   - **Por qué resiste.** Dice en qué umbral se cuentan las falsas alarmas, que el v2 dejaba en «remaining» sin decir después de qué. Ya no dice que un detector «separa» con un AUROC de 0,71, que era una contradicción. «ranks below … with an AUROC above 0.71» es lo que se midió (el máximo es 0,706).

7. «Before comparing detectors, measure ranking on clips whose label does not depend on what counts as speech, and report the rest separately.»
   - **Al pie de la letra.** Antes de comparar detectores, medir el ordenamiento entre fragmentos cuya etiqueta no cambia con la definición de voz, y dar aparte los demás.
   - **Por qué resiste.** El v2 cerraba con elegir umbrales en sesiones separadas, que es práctica de manual. Esta instrucción sale del diseño del artículo, tiene su momento y se puede aplicar a otro corpus con una fuente ambigua de voz (radio, mascotas, juguetes).

## Introducción, oración por oración

### Primer párrafo, el problema

8. «Pretrained voice activity detectors (VADs), speech recognisers and audio taggers can all serve as speech detectors without retraining, a recogniser through the stretches it transcribes and a tagger through its speech classes.»
   - **Al pie de la letra.** Tres tipos de modelos con pesos públicos se pueden usar como detectores de voz sin reentrenarlos, y la oración dice cómo se vuelve detector cada uno.
   - **Por qué resiste.** Reemplaza «Off-the-shelf speech detectors come from three families», una taxonomía inventada presentada como hecho. No afirma que existan tres familias. Dice qué modelos se usan y cómo, que es lo que el lector no puede adivinar del reconocedor. Queda una debilidad. Presenta el objeto y no le enseña al experto nada nuevo, pero fija a qué se llama detector en el resto.

9. «CHiME-Home, 4-s clips recorded in the lounge of a family home with a television (TV), marks live speech and TV as separate sources.»
   - **Al pie de la letra.** El corpus, con su glosa, marca la voz en vivo y la TV como fuentes distintas.
   - **Por qué resiste.** Es un hecho del corpus. «with a television» es lo que hace verdadera la oración siguiente, y reemplaza la primera oración del v2, que afirmaba de todas las grabaciones domésticas que parte de la voz viene de una TV.

10. «Its clips can therefore be scored against a live-speech label, positive for clips with live speech, or a live-or-TV label, positive also for clips with TV, depending on whether the application must ignore TV speech.»
    - **Al pie de la letra.** Por la anotación separada, los mismos fragmentos se pueden evaluar con dos etiquetas, y cuál corresponde depende de si la aplicación tiene que ignorar la voz de la TV.
    - **Por qué resiste.** El «therefore» se sigue de la oración anterior. Las dos convenciones se definen acá, antes de usarse. Lo que depende de la aplicación es si la voz de la TV es positiva, y no si «TV speech counts as speech», que era la tautología del v2.

11. «A public benchmark ran eight such detectors on 1946 of these clips and reported, under both labels, the area under the ROC curve (AUROC) and F1 at the threshold that maximises it.»
    - **Al pie de la letra.** Un benchmark público corrió ocho de esos detectores sobre 1946 fragmentos y publicó, para las dos etiquetas, AUROC y el F1 en el umbral que lo maximiza.
    - **Por qué resiste.** Dice lo que hizo el benchmark con su alcance, y por eso la objeción de la sección 2 («the benchmark that did») ya tiene referente. AUROC se expande sin definirse. «the threshold that maximises it» evita llamar «best threshold» al umbral de F1, porque en el resto «best threshold» es el que maximiza BA.

12. «Under the live-or-TV label, with 94.5% of the clips positive, answering "speech" to every clip already gives an F1 of 0.972, which is also the highest F1 that each detector with scores reaches.»
    - **Al pie de la letra.** Con 94,5 % de positivos, responder «speech» a todo ya da un F1 de 0,972, y ese es también el F1 más alto de cada detector que da puntajes.
    - **Por qué resiste.** «already» presenta el 0,972 como lo que es, la aritmética conocida de esa prevalencia, y no como el primer hallazgo del artículo. Lo que la oración agrega es un hecho del material que el experto no sabía, que los cinco detectores con puntaje alcanzan su mejor F1 justamente así. Sale «the constant answer», un nombre inventado. «each» evita leer «every» como el máximo entre detectores.

13. «Under the live-speech label the highest F1 of any detector is 0.861, against 0.806 for the same answer.»
    - **Al pie de la letra.** Con la etiqueta de voz en vivo, el mejor F1 entre los ocho es 0,861 y el de responder siempre «speech» es 0,806.
    - **Por qué resiste.** Cada cifra dice qué es y con qué se compara, y muestra que los detectores sí se equivocan, que es el supuesto de la oración siguiente. Lo que la diferencia no dice lo dice la oración 14.

14. «Neither F1 says whether a detector errs because its scores do not separate speech from other sounds, because its threshold does not match their scale, or because the label counts as speech something other than what raises them.»
    - **Al pie de la letra.** Ninguno de los dos valores de F1 dice si un detector se equivoca por sus puntajes, por su umbral o por la etiqueta.
    - **Por qué resiste.** «Neither F1» remite a los dos valores recién dados. El v2 decía «Such scores … because its scores», con «scores» para las métricas y para la salida del detector en la misma oración. «errs» no supone nada que no se haya mostrado (0,861 es menos que 1). Sin «fails», que suponía fallas. «other sounds» en lugar de «household sounds», porque la TV también es un sonido de la casa.

15. «Each cause calls for a different remedy, another detector or in-domain training data, a threshold set on labelled recordings of the environment, or information about the source of the speech.»
    - **Al pie de la letra.** Cada causa pide un remedio distinto, en el mismo orden.
    - **Por qué resiste.** Es lo transferible, qué haría distinto un investigador según la causa. «labelled recordings of the environment» reemplaza «a few labelled recordings», que era falso para un umbral que se elige con seis sesiones.

### Segundo párrafo, las partes

16. «The three causes enter at different points between a clip and the error count, and each would produce a different pattern in the results.»
    - **Al pie de la letra.** Entre el fragmento y el conteo de errores hay puntos distintos donde entra cada causa, y cada una produciría resultados distintos.
    - **Por qué resiste.** Reemplaza «The three causes act at successive stages of a clip-level decision, and each leaves its own trace in the measures», falsa para la definición, que no es una etapa del detector, y metafórica en «trace». «would produce» es condicional, lo que se espera si la causa está, y los tres puntos se dicen en las cinco oraciones siguientes.

17. «A detector maps a clip to a speech score, or directly to a decision.»
    - **Al pie de la letra.** El detector da un puntaje o una decisión por fragmento.
    - **Por qué resiste.** Incluye a los tres detectores que dan decisiones (WebRTC VAD y Whisper), que el v2 dejaba afuera al decir que todo detector da un puntaje.

18. «How well its scores order clips with speech above clips without it is its ranking, which AUROC measures.»
    - **Al pie de la letra.** Define el ordenamiento por lo que hace el puntaje y dice qué medida lo mide.
    - **Por qué resiste.** Es un término del artículo, marcado al definirse, y no explica el AUROC.

19. «Its decision rule compares the score with a threshold and answers "speech" or "no speech".»
    - **Al pie de la letra.** Define la regla de decisión por lo que entra y lo que sale.
    - **Por qué resiste.** Es un término del artículo, con las respuestas del sistema entre comillas.

20. «The evaluation compares that answer with a label, whose definition of speech fixes which answers are errors.»
    - **Al pie de la letra.** La evaluación compara la respuesta con una etiqueta, y lo que la etiqueta cuenta como voz decide qué es error.
    - **Por qué resiste.** Sin «Finally», que en el v2 seguía la secuencia de etapas como si evaluar fuera el último paso del detector. El sujeto es la evaluación.

21. «Ranking and decision rule belong to the detector, the definition to the evaluation.»
    - **Al pie de la letra.** Dos de las partes son del detector y una de la evaluación.
    - **Por qué resiste.** Dice la descomposición como es, que es lo que pide «Las partes y los términos», punto 2, en lugar de forzarla al armado de ERC-LM.

22. «Scores without evidence of speech give a low AUROC even between clips whose label does not depend on how TV is counted.»
    - **Al pie de la letra.** Si los puntajes no tienen evidencia de voz, el AUROC es bajo aun entre fragmentos cuya etiqueta no cambia con la TV.
    - **Por qué resiste.** La causa (falta de evidencia) y la medida (AUROC) son cosas distintas, así que no es la tautología del v2 («A poor ranking lowers AUROC», cuando el ordenamiento se había definido por el AUROC). Lo informativo está en «even between clips whose label does not depend on how TV is counted», que es la prueba de RQ1. Sale «spreads errors over all kinds of clips», que no significaba nada preciso.

23. «A misplaced threshold lowers balanced accuracy (BA) below that of the best threshold on the same clips and does not affect AUROC.»
    - **Al pie de la letra.** Un umbral mal puesto da menos BA que el mejor umbral sobre los mismos fragmentos y no cambia el AUROC.
    - **Por qué resiste.** Es sabido y va como premisa de la prueba de RQ2, no como hallazgo. Define «best threshold» en su primer uso. Sale «it moves the share of "speech" answers away from the share of positive clips», que no es verdad en general.

24. «A label that counts TV speech as negative, applied to scores that rise with speech from any source, concentrates the false alarms on clips with TV but no live speech.»
    - **Al pie de la letra.** Si la etiqueta cuenta la voz de la TV como negativa y el puntaje sube con la voz de cualquier fuente, las falsas alarmas caen en los fragmentos con TV y sin voz en vivo.
    - **Por qué resiste.** Dice la condición bajo la que ocurre. Reemplaza «A definition that the detector cannot follow», que personificaba al detector, y «it changes AUROC between labels although the scores stay the same», que vale para cualquier métrica.

### Tercer párrafo, cómo se ubica la respuesta

25. «The two annotations split the clips into live-speech clips, which contain live speech with or without TV, TV-only clips, with TV but no live speech, and background clips, with neither.»
    - **Al pie de la letra.** Define los tres grupos por las dos anotaciones.
    - **Por qué resiste.** «with or without TV» dice lo que el v2 callaba, que un fragmento de voz en vivo puede tener TV. Los tres términos se marcan al definirse.

26. «Live-speech and background clips carry the same label under both definitions, so AUROC between them measures ranking free of the definition.»
    - **Al pie de la letra.** Esos dos grupos tienen la misma etiqueta con las dos definiciones, así que el AUROC entre ellos mide el ordenamiento sin efecto de la definición.
    - **Por qué resiste.** El «so» es una inferencia válida. Es el control del que depende RQ1, dicho una sola vez (el v2 lo repetía en el método).

27. «We compute these measures from the per-clip decisions that the benchmark stored, without rerunning the detectors.»
    - **Al pie de la letra.** Las medidas salen de las decisiones guardadas, sin volver a correr nada.
    - **Por qué resiste.** Dice qué se hizo y qué no, y por qué algunas causas quedan como conjetura más adelante.

### Las preguntas

28. «RQ1 (ranking). Do the detectors' scores rank live-speech clips above background clips, or do they carry little evidence of live speech in this home?»
    - **Al pie de la letra.** Pregunta de dos ramas sobre los puntajes.
    - **Por qué resiste.** Nombra las dos ramas sin suponer fallas. El v2 seguía con «A high AUROC places the failures in…» y «a low one calls for a different detector», que suponía que había fallas y que después los resultados contradecían para el WebRTC VAD.

29. «RQ2 (decision rule). Under the live-speech label, how much BA does each detector lose at the default threshold of 0.5 relative to the best threshold on the same clips, and does a transferred threshold, chosen on the other recording sessions of the home, recover the loss?»
    - **Al pie de la letra.** Cuánta BA se pierde en 0,5 contra el mejor umbral, y si un umbral elegido en las otras sesiones la recupera.
    - **Por qué resiste.** Dice bajo qué etiqueta, qué se compara y con qué. Define el umbral transferido en el lugar donde aparece, y «recording sessions» se entiende sin el método.

30. «RQ3 (definition). At the best threshold, do the false alarms under the live-speech label fall on TV-only clips, and does any detector rank live-speech clips above TV-only clips well enough for a threshold to separate them?»
    - **Al pie de la letra.** Si las falsas alarmas caen en los fragmentos solo con TV, y si algún detector ordena la voz en vivo por encima de ellos lo bastante como para que un umbral los separe.
    - **Por qué resiste.** «false alarms» reemplaza «errors», porque los errores sobre fragmentos solo con TV bajo la etiqueta de voz en vivo son falsas alarmas. Dice en qué umbral se cuentan.

## Resto del artículo, oraciones corregidas

| Lugar | v2 | v3 | Por qué |
| --- | --- | --- | --- |
| Título | «… on Domestic Audio» | «… in a Home with a Television» | El estudio es una casa, y la tercera parte necesita la TV |
| Trabajo relacionado, RQ1 | «The three families detect speech by different mechanisms.» | «The eight detectors work by different mechanisms.» | La taxonomía de tres familias era inventada |
| Trabajo relacionado, RQ1 | «Taggers trained on such varied recordings could rank speech in domestic audio above the dedicated VADs» | «Taggers trained on the varied recordings of AudioSet could separate live speech from household sounds better than the VADs do» | «such» remitía a las grabaciones de prueba de Dinkel. «rank speech above the VADs» se leía como ordenar detectores |
| Trabajo relacionado, RQ2 | «Silero VAD recommends a threshold of 0.5, and RQ2 measures what this default costs» | «The Silero VAD documentation recommends …, which we also use as the default for the taggers» | Un detector no recomienda. «this default» era el de Silero, pero RQ2 aplica 0,5 a los cinco detectores con puntaje |
| Trabajo relacionado, RQ2 | «The best threshold also depends on the metric. … F1 at its best threshold can favour the constant answer» | «For F1, Lipton et al. … so maximising F1 over the threshold can favour answering "speech" to every clip» | «best threshold» nombraba el umbral de F1 y el de BA. «the constant answer» era un nombre inventado |
| Trabajo relacionado, RQ3 | «Some applications need a definition of speech narrower than acoustic speech, and the works that pursue one add …» | «Some applications must respond to only part of the speech, and the works below add …» | «acoustic speech» era vago y «the works that pursue one» hablaba de todos los trabajos |
| Trabajo relacionado, RQ3 | «in 311 h of recordings from homes with an F1 of 0.71» | «with an F1 of 0.71 on 311 h of recordings from homes» | Se leía «homes with an F1» |
| Trabajo relacionado, RQ3 | «… the annotation that tells errors of definition apart from errors of ranking and threshold.» | «…, and the benchmark that did reported per-label figures that confound ranking with the definition.» | La objeción obvia es que el benchmark sí evaluó estos detectores en estos fragmentos. Su F1 en el mejor umbral y su AUROC no mezclan el umbral, así que «the three» habría sido falso |
| Método, abordaje | «For RQ1, AUROC is computed only between live-speech and background clips, whose labels agree under both definitions.» | Sale | Repetía el control de la introducción |
| Método, abordaje | «… chosen on the other sessions of the home, which a deployment could set from a few labelled recordings» | «… which for the clips of each session maximises BA on the other six sessions» | Seis sesiones no son «a few labelled recordings». La nueva dice el procedimiento exacto |
| Método, abordaje | «We report BA rather than F1 because, under the live-or-TV label, the F1-maximising threshold …» y «The benchmark reported F1 …» | «BA replaces F1 because it gives 50% to answering "speech" to every clip.» | Las dos cifras pasaron a la introducción, donde se presentan como sabidas |
| Método, datos | «4-s clips from a lounge shared by two adults, two children and a TV» | «recorded in a lounge used by two adults and two children and equipped with a TV» | Una TV no comparte un living. En el v3 la primera versión, «a lounge with a TV, used by two adults», tampoco resistía, porque se leía que la TV la usaban dos adultos |
| Método, datos | «video game or TV» | «video game or TV, which we call TV» | El artículo llama TV a una etiqueta que también incluye videojuegos |
| Método, detectores | «The WebRTC VAD and Whisper output decisions, so a clip is "speech" if any of its frames is, and with a single operating point their AUROC equals their BA.» | «Frame-level scores and decisions are pooled by their maximum …» y «… so each has a single operating point, at which its AUROC between two groups equals its BA between them.» | El «so» no se seguía, porque dar decisiones no implica la regla de cualquier cuadro. «AUROC equals BA» era falso frente a la tabla (0,628 de AUROC y 59,5 de BA en la misma fila) |
| Resultados, RQ1 | «If a detector's scores carried no evidence of speech» | «… little evidence of live speech» | Sin ninguna evidencia el AUROC sería 0,5, y la pregunta es por la voz en vivo |
| Resultados, RQ1 | «The other detectors fail in different ways.» | «The three detectors that output decisions err in different ways.» | «fail» suponía la falla, y «the other» incluía a Silero VAD, que el párrafo no trata |
| Resultados, RQ1 | «Whisper misses 43% …» | «Both Whisper models miss 43% …» | Son dos modelos |
| Resultados, RQ1 | «RQ1 therefore splits the detectors. The taggers' scores rank live speech above other household sounds» | «In answer to RQ1, the taggers' scores rank live-speech clips above background clips» | La TV también es un sonido de la casa y es lo que los etiquetadores no separan |
| Resultados, RQ1 | «The WebRTC VAD and the recognisers already fail at ranking and call for a different detector» | «The WebRTC VAD and the recognisers leave no threshold to adjust, so improving them takes a different detector or clip rule» | Con un solo punto de operación su AUROC es su BA, así que no se mide el ordenamiento aparte de la regla. Y el mismo párrafo acababa de decir que una regla de varios cuadros bajaría las falsas alarmas del WebRTC VAD |
| Resultados, RQ2 | «… while Silero VAD answers "speech" to every clip, a BA of 50.0%.» | «Silero VAD loses 12.0 points, because at 0.5 it answers "speech" to every clip» | El cuerpo no decía la pérdida de Silero, que el resumen sí cuenta |
| Resultados, RQ2 | «No Silero clip reaches 0.75» | «No clip-level Silero score reaches 0.75» | Un fragmento no alcanza un valor, su puntaje sí |
| Resultados, RQ2 | «its best threshold is 0.05, the lowest tested» | «… the lowest above zero» | El 0 está entre los 21 umbrales |
| Resultados, RQ2 | «pooling over the whole 4-s clip lowers the score of short utterances» | «the clip-level output of E-PANNs gives short utterances a low score» | E-PANNs no agrega cuadros, da una salida por fragmento, como dice el método |
| Resultados, RQ2 | «gains over 0.5 of … that bring both within 0.5 points» | «gains over the default threshold … within half a point» | «0.5» nombraba un umbral y una diferencia de BA en la misma oración |
| Resultados, RQ2 | «a threshold transferred within the home corrects it» | «the transferred threshold recovers the loss, within a wide interval for Silero VAD» | Para Silero el intervalo incluye el cero |
| Resultados, RQ2 | «Since the scores are the same under both labels, the gap lies in the 525 TV-only clips.» | «Since the two labels differ only on the 525 TV-only clips, the gap comes from them.» | La inferencia se apoya en dónde difieren las etiquetas, no en que los puntajes sean los mismos |
| Resultados, RQ3 | «If TV caused the remaining errors» | «If the definition caused the false alarms left at the best threshold» | La causa que se prueba es la etiqueta, no la TV, y «remaining» no decía después de qué |
| Resultados, RQ3 | «such as the media-sound detector of Papayiannis et al., and these scores carry it only weakly» | «such as a media-sound detector like that of Papayiannis et al. provides, and these speech scores carry it only weakly» | Un detector no es evidencia, la provee |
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
| Conclusión, controles | «…, set the threshold on held-out sessions, and report BA rather than F1 when most clips are positive.» | «Before applying a default threshold, inspect the range …, since a rescaling such as a second logistic function can place every score above it.» | Elegir el umbral en datos separados y preferir BA a F1 con mucha prevalencia son de manual. Queda el control propio de este artículo, con su porqué |
| Conclusión, límites | «Beyond the limits stated with each result, …» y «a clip full of speech» | «The study covers …» y «a clip with continuous speech» | Frase de relleno y palabra de la calle |

## Conteo

Salida de `scripts/control_tex.py paper/paper_v3.tex --prosa` (`tools/salida/control_tex_v3.txt`).

```
Resumen: 197 palabras
    12  ranking
     7  decision rule
    12  definition
    11  live-speech label
     7  live-or-TV label
    19  live-speech clips
    22  TV-only clips
    17  background clips
    18  best threshold
     6  transferred threshold
     9  default threshold
    13  pipeline
Ningún término prohibido en el cuerpo
Prosa sin punto y coma, dos puntos ni guiones largos
```

Prohibidos controlados. Los del v1 y el v2 (`docs/ESQUEMA_v1.md`, `docs/ESQUEMA_v2.md`) y los que salieron de la lectura literal del v2 (constant answer, families, stage, stages, successive, trace, traces, other household sounds, cannot follow, fail, fails, failure, failures, up to, a few labelled, lowest tested, stored decisions, TV clips, aggregate scores, leaves its own).

## Páginas

`scripts/paginas_pdf.py` no se pudo correr porque no hay PDF. `tools/estimar_paginas.py` (`tools/salida/paginas_estimadas_v3.txt`).

| Supuesto | v2 | v3 |
| --- | --- | --- |
| Palabras de texto corrido | 3055 | 3107 |
| Resumen | 176 | 197 |
| 9 pt, 60 líneas por columna | 6,77 columnas (3,39 páginas) | 6,92 columnas (3,46 páginas) |
| 10 pt, 54 líneas por columna | 8,22 columnas (4,11 páginas) | 8,35 columnas (4,18 páginas) |

El v3 ocupa unos siete renglones más que el v2. En el supuesto de 9 pt sobra más de media página, y en el de 10 pt los dos se pasan de las cuatro páginas. Lo confirma `paginas_pdf.py` sobre el PDF.

## Lo que queda abierto

- El resumen tiene 197 palabras contra 176 del v2 y el tope provisorio de 170 (PREGUNTAS 3). Lo que lo alarga es decir contra qué umbral se pierde, cuáles son los tres detectores, por qué el pipeline importa y por qué un reconocedor es un detector. Si hay que recortar, lo primero es «To separate them,» y la glosa de Whisper.
- La lectura se hizo sobre el texto plano. Hay que repetirla sobre el PDF, en especial dónde caen la tabla y la figura.
- El rótulo del eje de la figura dice «at the best threshold», que no vale para el WebRTC VAD ni para Whisper. La figura no se tocó, y la leyenda lo aclara.
- La cita del benchmark sigue como `\todo{}` (PREGUNTAS 1).
