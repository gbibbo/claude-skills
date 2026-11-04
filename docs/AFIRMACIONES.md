# Registro de afirmaciones

Abierto el 4 de noviembre de 2026 con el v1 y actualizado en cada pasada hasta el v13. Revisado el mismo día con la evaluación externa del v13 (`docs/EVALUACION_v13.md`), que mostró dos entradas equivocadas (R1.3 y C2), marcadas en su lugar. Revisado otra vez con la evaluación externa del v14 (`docs/EVALUACION_v14.md`), que mostró que R3.5 sostenía una frase más fuerte que la tabla y que el resumen había perdido las premisas que limitan R1.3 y R2.2. Vale para el v15, la versión entregada. Cada afirmación del artículo tiene sus premisas, la fuente de cada número, sobre qué se midió, si es confirmatoria o exploratoria, qué no permite concluir y cómo estuvo escrita en cada versión. Las decisiones de método van al final, cada una con el requisito de la pregunta que la justifica y el documento donde consta el motivo.

**Lo común a todas.** Todo el análisis es exploratorio. Los grupos, el umbral validado entre sesiones y el bootstrap se definieron después de conocer las cifras agregadas del benchmark (`docs/CONTENIDO.md`, «Cómo se midió»). Nada se fijó antes de ver los datos. Datos, CHiME-Home, 1946 fragmentos de 4 s de una sola casa, 7 sesiones y 58 segmentos continuos. Detectores sin reentrenar, con las decisiones que el benchmark guardó en 21 umbrales. Salvo que se diga otra cosa, BA, umbral oráculo y falsas alarmas son con la definición de solo voz en vivo. Los intervalos son del 95 %, por bootstrap de 2000 remuestreos de los 58 segmentos, con los umbrales oráculo y validado reelegidos en cada remuestreo. Las cifras salen de `tools/salida/partes.csv` e `informe_partes.txt`, y las del clasificador trivial de `informe_analisis.txt`. `tools/verificar_cifras.py` las recalcula desde `metricas.csv` y coincide hasta el tercer decimal, salvo dos AUROC de la tabla (PREGUNTAS 5). Lo que cada trabajo citado sostiene sale de `docs/CONTENIDO.md`, «Trabajo previo», y de la verificación contra la fuente primaria que declara `paper/refs.bib`. No se volvió a verificar.

## El problema

**P1. El benchmark no muestra por qué fallan los detectores.**
- *Texto.* «Under both [target definitions], no detector exceeded the F1 of the all-positive baseline by more than 0.055.» «With 67.5 and 94.5% of the clips positive under the two definitions, labelling every clip as speech already yields an F1 of 0.806 and 0.972, and an uninformative classifier maximises F1 by doing exactly that [Lipton].»
- *Premisas.* El resultado es del benchmark, no de este trabajo. La cuenta del F1 trivial es 2p/(1+p). Lipton prueba lo del clasificador sin información.
- *Cifras.* 0,055 es el F1 máximo de PaSST con solo voz en vivo (0,861) menos 0,806. 0,806 y 0,972 de `informe_analisis.txt`.
- *No permite concluir.* Que los detectores no tengan información sobre la voz, ni que la tengan. Solo que el F1 cerca del trivial no distingue entre las causas.

**P2. Tres fuentes de error con remedios distintos.**
- *Texto.* Introducción, tercer párrafo. Puntaje que no discrimina (otro detector o datos del dominio), umbral que no corresponde a la distribución de puntajes (otro umbral), detector que responde a la voz de cualquier fuente cuando la definición cuenta solo la voz en vivo (información sobre la fuente).
- *Premisas.* El camino de una decisión por fragmento. La tercera fuente no es una etapa del detector sino la comparación con la etiqueta, y el texto no la llama etapa.
- *No permite concluir.* Que sean las únicas fuentes posibles. Las etiquetas débiles (una por fragmento de 4 s) son otra fuente de error, que va en los límites.

**P3. La anotación separada aísla las tres.**
- *Texto.* «Live-speech and background clips carry the same label under both definitions, so how well a detector's scores separate them does not depend on the definition, and the definitions differ only on TV clips.»
- *Premisas.* Cruce de etiquetas de `informe_analisis.txt`. 1314 fragmentos positivos con las dos, 107 negativos con las dos, 525 que cambian.
- *No permite concluir.* Que el AUROC entre voz en vivo y fondo mida la discriminación de toda voz en vivo frente a todo sonido, porque el fondo tiene solo 107 fragmentos de una casa.

## RQ1, discriminación

**R1.1. Los etiquetadores discriminan la voz en vivo del fondo.**
- *Texto.* «AUROC from 0.934 (E-PANNs) to 0.985 [0.976, 0.992] (PaSST). At their oracle thresholds they reach hit rates of 83 to 90% on live-speech clips at false-alarm rates of at most 3% on background clips.» Resumen del v15, «The four AudioSet taggers discriminate live speech from household sounds (AUROC ≥ 0.93), whereas the voice activity detectors and Whisper models offer too few operating points to judge their discrimination».
- *Antes.* Resumen del v14, «whereas the other detectors separate them less well». [REFUTADO 2026-11-04 por la evaluación externa del v14 (síntoma 1). Al lado de «poor discrimination» se lee como mala discriminación de los otros cuatro, que R1.2 y R1.3 no permiten concluir. Lo correcto es que tienen demasiado pocos puntos de operación para juzgarla.]
- *Cifras.* `auroc_viva_nada` 0,934, 0,972, 0,956, 0,985. `tasa_viva_en_umax_cmf` 0,870, 0,833, 0,901, 0,877. `tasa_nada_en_umax_cmf` 0,009, 0, 0,028, 0.
- *Referente.* Azar 0,5.
- *No permite concluir.* Que discriminen la voz en vivo de la voz de la TV (R3.2 dice que no). Que sirvan como detectores en esta casa, porque su BA en el oráculo es de 72 a 75 %. Que el resultado se mantenga en otras casas o con otro sonido de fondo. Que los etiquetadores sean mejores VAD en general. Que discriminen mejor que los detectores de solo decisiones en un sentido estricto, porque el AUROC de un solo punto no es comparable con el de una curva. Por eso el resumen del v14 dice que los otros «separate them less well», que es lo medido.
- *Antes.* Resumen del v1, «The four taggers discriminate live speech from background sounds (AUROC ≥ 0.93), unlike the voice activity detectors and Whisper models». [REFUTADO 2026-11-04 por el cotejo con R1.2. Silero VAD no discrimina mal según el artículo, su 0,801 probablemente está subestimado. Desde el v2, «better than the voice activity detectors and Whisper models», que vale para los ocho valores sin afirmar que los otros discriminen mal.]

**R1.2. Silero VAD, 0,801, probablemente subestimado.**
- *Texto.* «Silero VAD reaches 0.801 [0.746, 0.849], probably an underestimate, because only four thresholds fall inside its range and a trapezoid through few points lies below a concave ROC curve.»
- *Premisas.* La transformación del pipeline deja cuatro umbrales dentro del rango. Inferencia, no medida.
- *No permite concluir.* Que Silero VAD discrimine tan bien como los etiquetadores, ni que discrimine mal. Por eso el resumen no puede poner a Silero VAD entre los que discriminan mal.

«**R1.3. Los detectores de solo decisiones discriminan mal, cada uno por su motivo.**»
[REFUTADO 2026-11-04 por la evaluación externa del v13 (síntoma 4). Con un solo punto de operación el AUROC es la BA y no separa la discriminación del punto de operación, así que la medida no permite decir que discriminen mal. Lo correcto es que sus decisiones separan mal la voz en vivo de los sonidos de la casa, y que sin un puntaje que volver a umbralizar su remedio es otro detector u otra regla de agregación. Así lo dice el v14.]

**R1.3 desde el v14. Las decisiones de los detectores de solo decisiones separan mal la voz en vivo de los sonidos de la casa, cada uno por su motivo.**
- *Texto.* «0.628 to 0.773». WebRTC VAD, 42 % de falsas alarmas en el fondo, una tasa de 0,14 % por cuadro con 400 cuadros independientes la produciría, y una regla de varios cuadros probablemente la bajaría. Whisper pierde 43 % de la voz en vivo, conjetura de voz corta, lejana o de niños, que escucharlos probaría. Whisper small 19 % de falsas alarmas en el fondo contra 3 % de tiny, posiblemente por texto alucinado.
- *Cifras.* `auroc_viva_nada` 0,628, 0,773, 0,694. `tasa_nada_en_05` de WebRTC 0,421. 1 − (1 − 0,0014)^400 = 0,43. `tasa_viva_en_umax_cmf` de los Whisper 0,574 y 0,575. `tasa_nada` 0,187 y 0,028.
- *Fuerza.* Las tasas son evidencia. El cálculo por cuadro supone independencia y es una inferencia. La regla de varios cuadros, la voz no transcrita y el texto alucinado son hipótesis sin probar, y el texto las dice con «would probably», «we conjecture» y «possibly».
- *No permite concluir.* Que la causa de las pérdidas de Whisper sea la voz de niños, ni que Whisper small alucine en estos fragmentos. Que sus modelos no tengan información sobre la voz. Su AUROC de un punto no separa discriminación de punto de operación, y el método lo dice desde el v14.

**R1.4. Respuesta a RQ1.**
- *Texto del v15.* «the taggers' scores carry the information to discriminate live speech from household sounds, and a lack of discrimination explains little of their error. The decisions of the decision-only detectors separate live speech from household sounds poorly, and with no score to re-threshold, their remedy is another detector or frame aggregation rule.» El v14 decía lo mismo con otras palabras.
- *Antes.* v5 a v13, «The decision-only detectors discriminate poorly and have no threshold to tune». [REFUTADO 2026-11-04, como R1.3.]
- *No permite concluir.* Nada sobre Silero VAD, que queda fuera de las dos frases.

## RQ2, umbral de decisión

**R2.1. Lo que cuesta el umbral por defecto.**
- *Texto.* PaSST pierde 4,8 puntos en 0,5 y PANNs menos de uno, «so their default threshold lies near the oracle» desde el v14. E-PANNs 19,2 y AST 18,0, con tasas de aciertos de 36 y 39 % en 0,5. Silero VAD 12,0, porque en 0,5 clasifica todo como voz.
- *Criterio de «misplaced», desde el v14.* Una brecha grande entre la BA en el umbral por defecto y en el oráculo, la huella de 4.2. Lo cumplen E-PANNs, AST y Silero VAD (de 12 a 19 puntos), no PANNs (menos de uno) ni PaSST (4,8).
- *Cifras.* `ba05_cmf` y `bamax_cmf` (tabla). `tasa_viva_en_05` 0,358 y 0,393. Silero `ba05_cmf` 0,500 y `tasa_*_en_05` 1,0.
- *Referente.* La BA en el umbral oráculo, y el 50 % del clasificador trivial.

**R2.2. Las causas son distintas.**
- *Texto.* Silero VAD y AST por las transformaciones del pipeline. Ningún puntaje de Silero llega a 0,75, como predice el mapa a [0,50, 0,73]. El umbral oráculo de AST es 0,15, coherente con una softmax. E-PANNs sin transformación, umbral oráculo 0,05 contra 0,80 de PANNs, conjetura de la salida única por fragmento.
- *Cifras.* Tasa de positivos de Silero 0 desde el umbral 0,75 (`informe_analisis.txt`). `umax_cmf` 0,15, 0,05, 0,80.
- *Fuerza.* Lo de Silero es evidencia, lo de AST es coherencia y no prueba, lo de E-PANNs es conjetura.
- *No permite concluir.* Que Silero VAD o AST, tal como se publicaron, tengan mal puesto el umbral de 0,5. Las cifras describen el pipeline del benchmark.

**R2.3. El umbral validado entre sesiones recupera la pérdida.**
- *Texto.* «The cross-validated threshold recovers that loss. It brings AST to 74.4% and E-PANNs to 74.3%, gains over the default threshold of 17.5 [12.1, 23.0] and 19.2 [14.8, 22.9] points, within half a point of the oracle. For Silero VAD the gain is 12.0 points, with an interval of [−3.8, 20.0] that includes zero.» Desde el v14 suma «The BA of PANNs and PaSST changes by less than three points», que se lee en la tabla (69,5 contra 71,1 y 72,5 contra 69,7). Resumen del v15, «For two taggers, one with benchmark-rescaled scores, the default threshold costs about 18 balanced-accuracy points against the best threshold, which a threshold selected on other recording sessions recovers». Conclusión del v15, la pérdida de Silero VAD se recupera «with an interval that includes zero».
- *Antes.* Resumen del v14, sin «one with benchmark-rescaled scores». [REFUTADO 2026-11-04 por la evaluación externa del v14 (síntoma 2). Contaba la pérdida de AST como falla del detector, que R2.2 no permite concluir.]
- *Antes.* Resumen del v2 al v13, «one selected on other recording sessions raises balanced accuracy from about 56% to 74%». [REFUTADO 2026-11-04 por la evaluación externa del v13 (síntoma 7). La cifra juntaba dos detectores y no decía cuánto quedaba hasta el oráculo. Lo correcto es lo que cuesta el umbral por defecto en cada uno, unos 18 puntos (19,2 y 18,0), y que el umbral validado lo recupera hasta medio punto del oráculo.]
- *Supervisión.* Usa las etiquetas de las otras seis sesiones de la misma casa. No usa etiquetas de la sesión evaluada.
- *Cifras.* `baloso_cmf` 0,744 y 0,743, `gan_loso_cmf` con sus intervalos. Los 18 puntos del resumen son la pérdida de E-PANNs (19,2) y AST (18,0) en 0,5 frente al oráculo.
- *No permite concluir.* Que funcione sin etiquetas del dominio, ni entre casas. Que mejore a todos los detectores, porque en PANNs la ganancia es −1,6 [−5,0, 2,3] y en PaSST 2,8 [−0,7, 6,3] (no van en el texto, están en la tabla como BA).

**R2.4. Lo que queda en el oráculo nace en los fragmentos con TV.**
- *Texto.* «Even at the oracle threshold, the taggers reach only 72 to 75% BA under the live-only target, against 87 to 91% under the TV-inclusive target. The two definitions differ only on the 525 TV clips, so the difference arises there.»
- *Cifras.* `bamax_cmf` 0,719 a 0,749, `bamax_cmfv` 0,872 a 0,914.
- *Premisa.* P3. La inferencia es lógica, porque es el único conjunto donde difieren las etiquetas.

## RQ3, fuente de la voz

**R3.1. El audio de la TV sube los puntajes de los etiquetadores.**
- *Texto desde el v14.* «At their oracle thresholds, the taggers raise false alarms on 46 to 48% of the TV clips, against at most 3% of the background clips, and with about five TV clips per background clip, the TV clips make up 99 to 100% of their false alarms. Their AUROC between TV and background clips, from 0.71 to 0.85, shows that TV audio raises their speech scores.» Resumen del v14, «At the best threshold, the taggers classify about half of the TV clips without live speech as speech, against at most 3% of background clips, and separate them poorly from live-speech clips».
- *Premisa de la parte.* La parte de las falsas alarmas que cae en la TV depende del tamaño de los grupos (525 contra 107). Lo que no depende es la tasa, 46 a 48 % contra 3 % o menos, y el AUROC entre TV y fondo.
- *Antes.* Resumen del v5 al v13, «nearly all the taggers' false alarms fall on TV clips without live speech». [REFUTADO 2026-11-04 por la evaluación externa del v13 (síntoma 6). La parte sola puede ser un efecto de la proporción de grupos. Lo correcto es la tasa en cada grupo.]
- *Cifras.* `tasa_tv_en_umax_cmf` 0,461 a 0,480. Composición de falsos positivos de `informe_analisis.txt`, 0,99 a 1,00. `auroc_tv_nada` 0,710 a 0,851.
- *Condición.* En el umbral oráculo de cada etiquetador. Las cifras del resumen, «about half» y «at most 3%», son 46 a 48 % y 0 a 2,8 % (`tasa_nada_en_umax_cmf`).
- *No permite concluir.* Que sea la voz de la TV y no otro audio de la TV lo que sube los puntajes. La anotación marca la fuente, no la voz.

«**R3.2. Ningún umbral separa la voz en vivo de la TV.**»
[REFUTADO 2026-11-04 por la evaluación externa del v14 (síntoma 3). El rótulo es más fuerte que la tabla, porque L/TV de 0,64 a 0,71 está por encima del azar. Lo que vale es la oración del cuerpo, ningún umbral detecta la mayor parte de la voz en vivo sin muchas falsas alarmas en la TV, y que los puntajes separan los dos grupos solo débilmente.]

**R3.2 desde el v15. Los puntajes separan los fragmentos con TV de los de voz en vivo solo débilmente.**
- *Texto.* «The AUROC between live-speech and TV clips is 0.64 to 0.71 for the taggers, the highest for PaSST at 0.706 [0.578, 0.813], and 0.58 to 0.61 for the other detectors. No threshold can then detect most live speech without many false alarms on TV clips.» Separar requiere información de la fuente, que un detector de sonido de medios como el de Papayiannis podría dar y que estos puntajes codifican poco.
- *Cifras.* `auroc_viva_tv`.
- *No permite concluir.* Que un detector de sonido de medios lo resuelva. Eso no se probó.

**R3.3. Todo detector clasifica como voz 35 a 50 % de la TV, entre sus tasas en voz en vivo y en fondo.**
- *Cifras.* `tasa_tv_en_umax_cmf` 0,352 a 0,501. Figura 1.

**R3.4. Con la TV como voz, los etiquetadores pierden 34 a 54 % de la TV.**
- *Texto.* Conjetura, esos fragmentos tienen audio de TV sin voz, porque la anotación marca una fuente y no la voz. Anotar la voz lo probaría. Si es cierta, los errores con las dos definiciones salen de puntajes que responden a la voz de cualquier fuente.
- *Cifras.* `tasa_tv_en_umax_cmfv` 0,461, 0,630, 0,480, 0,657.
- *No permite concluir.* Que los puntajes ignoren el audio de TV sin voz. Es una conjetura.

**R3.5. Respuesta a RQ3.**
- *Texto desde el v15.* «So, for RQ3, TV audio raises the taggers' speech scores toward those of live speech, and their scores separate TV clips from live-speech clips only weakly.» Conclusión, «TV audio raises the taggers' speech scores, which separate TV clips from live-speech clips only weakly (RQ3).»
- *Antes.* v14, «TV audio raises the taggers' speech scores so much that no threshold separates TV clips from live-speech clips», también en RQ3 y en la conclusión. [REFUTADO 2026-11-04 por la evaluación externa del v14 (síntoma 3). Con L/TV de 0,64 a 0,71, algún umbral separa algo. Lo correcto es «only weakly», y en el cuerpo, que ningún umbral detecta la mayor parte de la voz en vivo sin muchas falsas alarmas en la TV.]
- *Antes.* v5 a v13, «nearly all the false alarms that remain at the oracle threshold fall on TV clips, and no threshold separates these clips…». [REFUTADO 2026-11-04 por la evaluación externa del v13 (síntoma 6), como R3.1.]
- *Premisas.* R3.1 y R3.2.
- *No permite concluir.* Que casi todo el error caiga en la TV. Las pérdidas de voz en vivo, de 10 a 17 % en el oráculo, también son error y no caen en la TV. Que los puntajes respondan a la voz de cualquier fuente, que depende de la conjetura de R3.4.
- *Antes.* v1 a v4, «nearly all the error that remains… falls on TV clips… because the scores respond to speech regardless of its source». [REFUTADO 2026-11-04 por la lectura literal del v4. Lo que cae casi todo en la TV son las falsas alarmas, y la causa medida es que el audio de la TV sube los puntajes, no que respondan a la voz de cualquier fuente.]

## La conclusión y el cierre del resumen

«**C1. Remedio para los etiquetadores.** Resumen, «Removing them calls for information about the source of the speech, not for a better detector», donde «them» son las falsas alarmas. Conclusión desde el v6, «The taggers' errors thus call for a threshold chosen in the home and for information about the source of the speech, not for a better detector.»»
[REFUTADO 2026-11-04 por la evaluación externa del v13 (síntomas 1, 2 y 5). «the source of the speech» supone que lo que sube los puntajes es voz, y la anotación marca la fuente (R3.1). «not for a better detector» opone dos cosas que no se excluyen, porque un detector que usa la fuente también es mejor. «The taggers' errors… a threshold chosen in the home» le da un umbral mal puesto a los cuatro etiquetadores, y lo tienen dos. Lo correcto es lo que sigue.]

**C1 desde el v14. Remedio para las falsas alarmas de los etiquetadores.** Resumen del v15, «These false alarms call for a cue that separates live speech from TV audio». En el v14 seguía «not for better discrimination of speech from household sounds», que el v15 deja solo en la conclusión para que entren en el resumen las premisas de R1.3 y R2.2. Conclusión, «Their false alarms on TV clips thus call for a cue that separates live speech from TV audio, not for better discrimination of speech from household sounds.»
- *Premisas.* R1.1 (ya discriminan la voz en vivo de los sonidos de la casa) y R3.2 (no separan la voz en vivo de la TV).
- *No permite concluir.* Que un detector de sonido de medios resuelva las falsas alarmas, porque no se probó. Que nada acústico pueda separarlas. Que los etiquetadores no se beneficien de mejor discriminación en sus pérdidas de voz en vivo, que son de 10 a 17 % en el oráculo.

«**C2. Los tres controles, desde el v6.** (1) Antes de reemplazar un detector, medir su AUROC entre fragmentos cuya etiqueta no depende de la definición, porque solo un valor bajo ahí muestra que sus puntajes no tienen información sobre la voz. (2) Informar la BA en el umbral por defecto al lado de ese AUROC, porque un AUROC alto con una BA baja apunta a un umbral que sesiones etiquetadas del mismo dominio pueden reestimar. (3) Antes de atribuir las falsas alarmas que quedan a una mala discriminación, contar cuántas caen en fragmentos cuya etiqueta depende de la definición, porque esas piden información sobre la fuente y no un detector mejor.
- *Aplicados al propio caso.* El primero dice que los etiquetadores no se reemplazan (AUROC de 0,93 a 0,99) y que WebRTC VAD y Whisper sí son candidatos a reemplazo. El segundo señala a E-PANNs y AST (AUROC 0,93 y 0,96, BA cerca de 56 % en 0,5), y otras sesiones recuperan 17 a 19 puntos. En PANNs no señala nada, y el umbral validado no lo mejora. El tercero lleva las falsas alarmas de los etiquetadores a la TV. Llevan a la conclusión del artículo.
- *No permite concluir.* Que el segundo control funcione sin etiquetas del dominio, ni entre casas.
- *Antes.* v1 a v5, el segundo control pedía elegir el umbral en sesiones etiquetadas «since a clip-level and a frame-wise output placed the oracle threshold at 0.05 and 0.80». [REFUTADO 2026-11-04 por la pasada de una idea en un lugar. Repetía cifras del cuerpo, y sin ellas era una práctica de manual. Lo que el artículo agrega es cómo reconocer que el problema es el umbral.]»
[REFUTADO 2026-11-04 por la evaluación externa del v13 (síntoma 3). El cotejo con el propio caso se hizo de memoria. Aplicado fila por fila, el segundo control señala también a PANNs (AUROC 0,972, BA 71,1 en 0,5) y a PaSST (0,985 y 69,7), y el umbral validado no los mejora. La causa es que comparaba el AUROC entre voz en vivo y fondo con una BA que cuenta los fragmentos con TV como negativos, así que un AUROC alto con una BA baja puede venir del umbral o de la TV, que es lo que el artículo separa. El tercer control contaba falsas alarmas, que dependen del tamaño de los grupos (síntoma 6).]

**C2 desde el v14. Los tres controles.** (1) Antes de reemplazar un detector, medir su AUROC entre fragmentos cuya etiqueta no depende de la definición, porque solo un valor bajo ahí muestra que sus puntajes no tienen información sobre la voz. Ese AUROC necesita puntajes, porque un solo punto de operación mezcla discriminación y umbral. (2) Juzgar el umbral por defecto por la brecha de BA hasta el oráculo, porque solo una brecha grande apunta a un umbral que otras sesiones etiquetadas pueden reestimar. Hasta el v14 seguía «y no por un AUROC alto al lado de una BA baja…», que discutía el control del v13 y no uno de este artículo (síntoma 5 de la evaluación del v14). (3) Antes de atribuir falsas alarmas a una mala discriminación, comparar la tasa de falsas alarmas en los fragmentos cuya etiqueta depende de la definición con la de los otros negativos, porque una tasa mucho mayor ahí pide algo que separe las fuentes del sonido.
- *Aplicados fila por fila a la tabla.* El primero no reemplaza a los etiquetadores (AUROC de 0,934 a 0,985) y, para WebRTC VAD y Whisper, dice que su AUROC de un punto no basta para juzgar la discriminación. El segundo señala a E-PANNs (19,2 puntos), AST (18,0) y Silero VAD (12,0), no a PANNs (0,8) y apenas a PaSST (4,8). El umbral validado recupera los dos primeros, a Silero VAD le da 12,0 con un intervalo que incluye el cero y a PANNs y PaSST les cambia menos de tres puntos. El tercero, en los etiquetadores, da 46 a 48 % en la TV contra 3 % o menos en el fondo y apunta a la fuente. En WebRTC VAD da 50 % contra 42 %, que no apunta a la fuente, y coincide con su respuesta a RQ1. Llevan a la conclusión del artículo.
- *No permite concluir.* Que el segundo control funcione sin etiquetas del dominio, ni entre casas. Que el tercero diga qué señal separa las fuentes.

**C3. Límites.** Una casa, siete sesiones, 107 fragmentos de fondo. Umbral validado en la misma casa. AUROC aproximado por 21 umbrales. Etiquetas débiles.

## Las preguntas tal como quedaron

- **RQ1 (Discrimination).** «Do the scores of each detector discriminate live-speech clips from background clips, or do they lack discriminative information about live speech?»
- **RQ2 (Decision threshold).** «Does a threshold selected on the other recording sessions of the same home recover the balanced accuracy that the default threshold loses against the oracle threshold?»
- **RQ3 (Speech source), desde el v15.** «How far does TV audio raise the detectors' scores toward those of live speech?»
- *Antes.* v14, «Does TV audio raise the detectors' scores so much that no threshold separates TV clips from live-speech clips?». [REFUTADO 2026-11-04 por la evaluación externa del v14 (síntoma 3), como R3.5.]
- *Antes.* v6 a v13, «Do the false alarms that remain at the oracle threshold fall on TV clips or on background clips?». [REFUTADO 2026-11-04 por la evaluación externa del v13 (síntoma 6). La respuesta dependía del tamaño de los grupos.]
- *Antes.* Hasta el v4, RQ2 y RQ3 tenían dos preguntas cada una (cuánto pierde y cuánto recupera, cuánto cae en la TV y si los puntajes separan). Se partieron por la indicación de una pregunta por parte.

## Lo que el título pregunta y dónde se responde

- *Título desde el v2.* «Why Do Off-the-Shelf Speech Detectors Err in a Home with a Television?» En el v1 decía «Fail». [REFUTADO 2026-11-04 por la lectura en frío de las aperturas. «Fail» culpaba a los detectores de lo que en parte es un desajuste con la definición del objetivo.]
- *La respuesta, en el resumen del v15.* Igual que en el v14, salvo que los VAD y los Whisper aparecen con demasiado pocos puntos de operación para juzgar su discriminación, y la pérdida de uno de los dos etiquetadores con su reescalado. Lo del v14 decía así.
- *v14.* Los etiquetadores discriminan la voz en vivo de los sonidos de la casa (no es la discriminación), a dos de ellos el umbral por defecto les cuesta unos 18 puntos que otras sesiones recuperan (el umbral), y en el mejor umbral clasifican como voz la mitad de los fragmentos con TV contra 3 % o menos del fondo, y separan mal la TV de la voz en vivo (la fuente). Los otros detectores separan peor la voz en vivo de los sonidos. La conclusión da la misma respuesta sin cifras, nombra los mismos detectores para RQ2 y limita su última oración a las falsas alarmas.
- *Lo que un lector no debería llevarse.* Que los etiquetadores sean buenos detectores en esta casa (BA de 72 a 75 % en el oráculo). Que Silero VAD discrimine mal. Que el umbral validado funcione sin etiquetas del dominio o en otra casa. Que un detector de sonido de medios resuelva las falsas alarmas. Que las falsas alarmas en la TV respondan a voz y no a otro audio de la TV. Que el análisis haya sido confirmatorio.

## Decisiones de método

| Decisión | Requisito de la pregunta | Dónde consta el motivo |
| --- | --- | --- |
| AUROC entre voz en vivo y fondo para RQ1 | Medir la discriminación sin depender de la definición | CONTENIDO, «La anotación separada permite aislar las tres» |
| BA en lugar de F1 | Una medida que el clasificador trivial no infla, 50 % con las dos definiciones | CONTENIDO, «Se usa BA en lugar de F1 porque…» |
| Umbral por defecto 0,5 | Lo que un detector usado tal cual aplicaría | CONTENIDO. Silero lo recomienda. Para los etiquetadores no hay motivo escrito, y el texto lo dice como dato («we also apply») |
| Umbral oráculo | Un techo para la pérdida por umbral | CONTENIDO, «que ningún sistema desplegado conoce y que sirve de techo» |
| Umbral validado entre sesiones | Recuperar la pérdida sin etiquetas de la sesión evaluada | CONTENIDO, «Qué se encontró», segunda fuente |
| Tasa de positivos por grupo, AUROC entre grupos, parte de las falsas alarmas en la TV | Ver dónde caen los errores que dependen de la definición | CONTENIDO, «Para la tercera…» |
| Definición por defecto, solo voz en vivo | Ninguno escrito | Se dice como convención |
| Bootstrap por conglomerados de 58 segmentos | Los fragmentos de una grabación continua están correlacionados | CONTENIDO |
| Umbrales reelegidos en cada remuestreo | Que el intervalo incluya la variación de la elección | CONTENIDO lo dice, sin motivo. `lo_aprendido.md`, «Método», da el motivo general |
| Máximo sobre las diez clases de voz y canto, máximo sobre cuadros | Ninguno escrito | Se dice como dato |
| AUROC trapezoidal por 21 puntos | Solo están las decisiones guardadas | CONTENIDO |
| Conservar las dos transformaciones del pipeline | Solo están las decisiones guardadas | CONTENIDO. PREGUNTAS 4 |
