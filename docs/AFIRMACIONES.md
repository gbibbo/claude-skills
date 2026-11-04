# Registro de afirmaciones

Abierto el 4 de noviembre de 2026 con el v1 y actualizado en cada pasada. Cada afirmación del artículo tiene sus premisas, la fuente de cada número, sobre qué se midió, si es confirmatoria o exploratoria, qué no permite concluir y cómo estuvo escrita en cada versión. Las decisiones de método van al final, cada una con el requisito de la pregunta que la justifica y el documento donde consta el motivo.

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
- *Texto.* «AUROC from 0.934 (E-PANNs) to 0.985 [0.976, 0.992] (PaSST). At their oracle thresholds they detect 83 to 90% of the live-speech clips with at most 3% false alarms on background clips.» Resumen, «The four taggers discriminate live speech from background sounds (AUROC ≥ 0.93)».
- *Cifras.* `auroc_viva_nada` 0,934, 0,972, 0,956, 0,985. `tasa_viva_en_umax_cmf` 0,870, 0,833, 0,901, 0,877. `tasa_nada_en_umax_cmf` 0,009, 0, 0,028, 0.
- *Referente.* Azar 0,5.
- *No permite concluir.* Que discriminen la voz en vivo de la voz de la TV (R3.2 dice que no). Que sirvan como detectores en esta casa, porque su BA en el oráculo es de 72 a 75 %. Que el resultado se mantenga en otras casas o con otro sonido de fondo. Que los etiquetadores sean mejores VAD en general.

**R1.2. Silero VAD, 0,801, probablemente subestimado.**
- *Texto.* «Silero VAD reaches 0.801 [0.746, 0.849], probably an underestimate, because only four thresholds fall inside its range and a trapezoid through few points lies below a concave ROC curve.»
- *Premisas.* La transformación del pipeline deja cuatro umbrales dentro del rango. Inferencia, no medida.
- *No permite concluir.* Que Silero VAD discrimine tan bien como los etiquetadores, ni que discrimine mal. Por eso el resumen no puede poner a Silero VAD entre los que discriminan mal.

**R1.3. Los detectores de solo decisiones discriminan mal, cada uno por su motivo.**
- *Texto.* «0.628 to 0.773». WebRTC VAD, 42 % de falsas alarmas en el fondo, una tasa de 0,14 % por cuadro con 400 cuadros independientes la produciría, y una regla de varios cuadros probablemente la bajaría. Whisper pierde 43 % de la voz en vivo, conjetura de voz corta, lejana o de niños, que escucharlos probaría. Whisper small 19 % de falsas alarmas en el fondo contra 3 % de tiny, posiblemente por texto alucinado.
- *Cifras.* `auroc_viva_nada` 0,628, 0,773, 0,694. `tasa_nada_en_05` de WebRTC 0,421. 1 − (1 − 0,0014)^400 = 0,43. `tasa_viva_en_umax_cmf` de los Whisper 0,574 y 0,575. `tasa_nada` 0,187 y 0,028.
- *Fuerza.* Las tasas son evidencia. El cálculo por cuadro supone independencia y es una inferencia. La regla de varios cuadros, la voz no transcrita y el texto alucinado son hipótesis sin probar, y el texto las dice con «would probably», «we conjecture» y «possibly».
- *No permite concluir.* Que la causa de las pérdidas de Whisper sea la voz de niños, ni que Whisper small alucine en estos fragmentos.

**R1.4. Respuesta a RQ1.**
- *Texto.* «the taggers' scores carry the information needed to discriminate live speech from background sounds, and a lack of discrimination explains little of their error. The decision-only detectors discriminate poorly and have no threshold to tune, so their remedy is another detector or another rule for aggregating frames.»
- *No permite concluir.* Nada sobre Silero VAD, que queda fuera de las dos frases.

## RQ2, umbral de decisión

**R2.1. Lo que cuesta el umbral por defecto.**
- *Texto.* PaSST pierde 4,8 puntos en 0,5 y PANNs menos de uno. E-PANNs 19,2 y AST 18,0, con tasas de aciertos de 36 y 39 % en 0,5. Silero VAD 12,0, porque en 0,5 clasifica todo como voz.
- *Cifras.* `ba05_cmf` y `bamax_cmf` (tabla). `tasa_viva_en_05` 0,358 y 0,393. Silero `ba05_cmf` 0,500 y `tasa_*_en_05` 1,0.
- *Referente.* La BA en el umbral oráculo, y el 50 % del clasificador trivial.

**R2.2. Las causas son distintas.**
- *Texto.* Silero VAD y AST por las transformaciones del pipeline. Ningún puntaje de Silero llega a 0,75, como predice el mapa a [0,50, 0,73]. El umbral oráculo de AST es 0,15, coherente con una softmax. E-PANNs sin transformación, umbral oráculo 0,05 contra 0,80 de PANNs, conjetura de la salida única por fragmento.
- *Cifras.* Tasa de positivos de Silero 0 desde el umbral 0,75 (`informe_analisis.txt`). `umax_cmf` 0,15, 0,05, 0,80.
- *Fuerza.* Lo de Silero es evidencia, lo de AST es coherencia y no prueba, lo de E-PANNs es conjetura.
- *No permite concluir.* Que Silero VAD o AST, tal como se publicaron, tengan mal puesto el umbral de 0,5. Las cifras describen el pipeline del benchmark.

**R2.3. El umbral validado entre sesiones recupera la pérdida.**
- *Texto.* «The cross-validated threshold recovers the loss without labels from the evaluated session. It brings AST to 74.4% and E-PANNs to 74.3%, gains over the default threshold of 17.5 [12.1, 23.0] and 19.2 [14.8, 22.9] points, within half a point of the oracle. For Silero VAD the gain is 12.0 points, with an interval of [−3.8, 20.0] that includes zero.» Resumen, «one selected on other recording sessions raises balanced accuracy from about 56% to 74%».
- *Supervisión.* Usa las etiquetas de las otras seis sesiones de la misma casa. No usa etiquetas de la sesión evaluada.
- *Cifras.* `baloso_cmf` 0,744 y 0,743, `gan_loso_cmf` con sus intervalos. De 55,1 y 56,9 a 74,3 y 74,4 en el resumen.
- *No permite concluir.* Que funcione sin etiquetas del dominio, ni entre casas. Que mejore a todos los detectores, porque en PANNs la ganancia es −1,6 [−5,0, 2,3] y en PaSST 2,8 [−0,7, 6,3] (no van en el texto, están en la tabla como BA).

**R2.4. Lo que queda en el oráculo nace en los fragmentos con TV.**
- *Texto.* «Even at the oracle threshold, the taggers reach only 72 to 75% BA under the live-only target, against 87 to 91% under the TV-inclusive target. The two definitions differ only on the 525 TV clips, so the difference arises there.»
- *Cifras.* `bamax_cmf` 0,719 a 0,749, `bamax_cmfv` 0,872 a 0,914.
- *Premisa.* P3. La inferencia es lógica, porque es el único conjunto donde difieren las etiquetas.

## RQ3, fuente de la voz

**R3.1. Las falsas alarmas de los etiquetadores caen en la TV.**
- *Texto.* «the taggers raise false alarms on 46 to 48% of the TV clips, and these make up 99 to 100% of all their false alarms. Their AUROC between TV and background clips, from 0.71 to 0.85, shows that TV audio raises their speech scores.» Resumen, «nearly all false alarms of the taggers fall on clips with TV and no live speech».
- *Cifras.* `tasa_tv_en_umax_cmf` 0,461 a 0,480. Composición de falsos positivos de `informe_analisis.txt`, 0,99 a 1,00. `auroc_tv_nada` 0,710 a 0,851.
- *Condición.* En el umbral oráculo de cada etiquetador.
- *No permite concluir.* Que sea la voz de la TV y no otro audio de la TV lo que sube los puntajes. La anotación marca la fuente, no la voz.

**R3.2. Ningún umbral separa la voz en vivo de la TV.**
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
- *Texto.* «nearly all the error that remains at the oracle threshold falls on TV clips, and no threshold separates them from live-speech clips, because the scores respond to speech regardless of its source.»
- *Revisar.* «nearly all the error» vale para las falsas alarmas, no para las pérdidas de voz en vivo (10 a 17 % en el oráculo). Ver la lectura.

## La conclusión y el cierre del resumen

**C1. Remedio para los etiquetadores.** Resumen, «Removing them calls for information about the source of the speech, not for a better detector». Vale para las falsas alarmas en la TV. No permite concluir que los etiquetadores no se beneficiarían de un detector mejor en las pérdidas de voz en vivo.

**C2. Los tres controles.** (1) Antes de reemplazar un detector, medir el AUROC entre fragmentos cuya etiqueta no depende de la definición. (2) Antes de adoptar un umbral por defecto para la probabilidad de voz de un etiquetador, elegirlo en sesiones etiquetadas del dominio, porque una salida por fragmento y otra por cuadro pusieron el oráculo en 0,05 y 0,80. (3) Antes de atribuir las falsas alarmas a una mala discriminación, contar cuántas caen en fragmentos cuya etiqueta depende de la definición. Aplicados al propio caso llevan a la conclusión del artículo. El primero dice que los etiquetadores no se reemplazan, el segundo recupera 17 a 19 puntos en dos de ellos y el tercero lleva las falsas alarmas a la TV.

**C3. Límites.** Una casa, siete sesiones, 107 fragmentos de fondo. Umbral validado en la misma casa. AUROC aproximado por 21 umbrales. Etiquetas débiles.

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
