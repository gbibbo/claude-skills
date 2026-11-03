# Esquema del cuerpo del v1, una frase por párrafo

Escrito el 3 de noviembre de 2026 antes de redactar, a partir de `docs/CONTENIDO.md`, `docs/GENERO.md` y `docs/ESQUEMA_v7.md`, que cubría el título, el resumen y la introducción. Se conservan sus tres partes, su glosario y el orden de su introducción, y se extiende al trabajo relacionado, el método, los resultados y la conclusión. Lo que cambia respecto del v7 está marcado al final de cada tabla.

## La historia en cinco oraciones

Escrita sin mirar nada, en palabras comunes.

1. **El problema.** En una casa con televisor, ocho detectores de voz listos para usar casi no superan en F1 al clasificador que dice voz en todo, y esa cifra no dice si fallan sus puntajes, su umbral o la definición de qué cuenta como voz.
2. **Por qué le importa a un colega.** Cada una de esas causas pide un remedio de costo muy distinto, otro detector o datos de la casa, otro umbral o información sobre de dónde viene la voz, y quien elige un detector o lee una tabla de benchmark necesita saber cuál le toca.
3. **Qué se hizo.** Se reanalizaron las decisiones guardadas por fragmento, usando que el corpus anota aparte la voz de las personas y la TV, para medir cada causa en los fragmentos donde actúa sola.
4. **Qué se encontró.** Los etiquetadores de AudioSet separan muy bien la voz en vivo del fondo, el umbral por defecto les cuesta mucho a tres detectores y un umbral elegido en otras sesiones lo recupera, y lo que queda son falsas alarmas en fragmentos de TV, que ningún detector separa de la voz en vivo.
5. **Qué cambia.** Un F1 casi trivial en una casa no prueba que el detector no detecte voz, y medir la separación donde la etiqueta no depende de la definición, aparte de los errores donde sí depende, dice qué remedio necesita cada detector.

**Leída como la leería un colega.** El problema se entiende si se dice antes por qué el F1 casi trivial no informa (con muchos positivos el F1 del que dice siempre voz ya es alto, Lipton), y eso se presenta como conocido. Le importa a quien elige un detector para una casa, porque cambiar el umbral cuesta nada y cambiar de detector o sumar información de la fuente cuesta mucho. La quinta oración le dice algo que no sabía, que detrás de esas cifras los etiquetadores separan la voz en vivo con AUROC de 0,93 o más, y le deja un procedimiento para cualquier corpus donde la clase positiva es ambigua. Elegir el umbral en datos separados es una práctica conocida y no se vende como lección, pero el contenido fijo la recomienda, así que va como control con su razón propia del caso (las escalas que cambian entre detectores).

## Partes

No son etapas del detector. Son los tres elementos de los que depende que una decisión evaluada sea un error, el puntaje, el umbral que lo convierte en decisión y la definición que fija la etiqueta. La tercera pertenece a la evaluación y el texto lo dice.

| Parte | Mecanismo del que sale | Huella de un error en las medidas | Pregunta | Prueba | Expectativa | Subsección |
| --- | --- | --- | --- | --- | --- | --- |
| Discriminability | El puntaje no tiene información sobre la voz en vivo | AUROC bajo entre fragmentos con voz en vivo y de fondo, cuya etiqueta es la misma con las dos definiciones | RQ1 | AUROC L/B con bootstrap por segmentos | Exploratoria | 4.1 |
| Threshold calibration | El umbral no corresponde a la distribución de los puntajes | BA en 0,5 por debajo de la BA en el oráculo, con el AUROC intacto | RQ2 | BA en 0,5, en el oráculo y en el umbral validado entre sesiones | Exploratoria | 4.2 |
| Target definition | La etiqueta cuenta como negativa una voz a la que el puntaje responde | Con la TV negativa, falsas alarmas concentradas en los fragmentos de TV y AUROC L/TV bajo aunque el AUROC L/B sea alto | RQ3 | Parte de las falsas alarmas en TV, AUROC L/TV y TV/B, tasa de positivos por grupo | Exploratoria | 4.3 |

## Espacio

Cuatro páginas de cuerpo a 10 pt (sin `\ninept`, como el esqueleto del kit), ocho columnas.

| Sección | Columnas previstas | Columnas reales en el PDF |
| --- | --- | --- |
| Título y resumen | 0,6 | 0,6 en el v5 |
| Introducción | 1,3 | 1,6 |
| Trabajo relacionado | 0,6 | 0,8 |
| Método | 1,3 | 1,4 |
| Resultados, con tabla y figura | 3,0 | 3,0 |
| Conclusión | 0,6 | 0,6 |
| Total | 7,4 | 8,0, sin margen. El v1 se pasaba unas 4 líneas y el v3 unas 18 |

## Cifras del cuerpo

Todas recalculadas o leídas en `tools/salida/informe_partes.txt` e `informe_analisis.txt` el 3 de noviembre. Las de la tabla salen de las mismas medidas (`partes.csv`).

| Cifra | Dónde va | Salida que la produce | Referente |
| --- | --- | --- | --- |
| 0,055 de margen de F1 | Intro 2 | f1max_cmf de PaSST 0,861 menos 0,806 (`informe_partes.txt`) | El all-positive baseline |
| 94,5 % de positivos, F1 0,972 | Intro 2 | `informe_analisis.txt`, prevalencia cmfv y F1 de decir siempre voz | Lipton |
| 1314, 525, 107 | Intro 4 y Método | cruce de etiquetas | Describen el corpus |
| 1946 fragmentos, 4 s, 16 kHz, 7 sesiones, 58 segmentos | Método | `informe_analisis.txt` y CONTENIDO | Ninguno |
| 67,5 % y 94,5 % de positivos | Método | prevalencias | Ninguno |
| 21 umbrales, de 0 a 1 cada 0,05 | Método | CONTENIDO | Ninguno |
| [0,50, 0,73], 4 de 21 umbrales | Método | logística sobre [0, 1], tasas por umbral de Silero | Ninguno |
| 2000 remuestreos | Método | CONTENIDO | Ninguno |
| AUROC L/B 0,934 a 0,985 [0,976, 0,992] | 4.1 | auroc_viva_nada | 0,5, el azar |
| 83 a 90 % detectados, a lo sumo 3 % de falsas alarmas | 4.1 | tasa_viva y tasa_nada en umax_cmf | Ninguno, dice qué es un AUROC alto |
| Silero 0,801 [0,746, 0,849] | 4.1 | auroc_viva_nada | Los etiquetadores |
| 0,628 a 0,773 | 4.1 | auroc_viva_nada de los de decisión | Los etiquetadores |
| WebRTC 42 %, 0,14 % por cuadro, 400 cuadros | 4.1 | tasa_nada 0,421, 1−(1−p)^400 = 0,421 da p = 0,00137 | Cuadros independientes |
| Whisper 43 % perdidos | 4.1 | 1 − tasa_viva 0,574 y 0,575 | Ninguno |
| Whisper small 19 %, tiny 3 % | 4.1 | tasa_nada 0,187 y 0,028 | Entre sí |
| PANNs 71,1 contra 71,9, PaSST 4,8 | 4.2 | ba05 y bamax | El oráculo |
| E-PANNs 19,2, AST 18,0 (56,9 contra 74,9), 36 y 39 % | 4.2 | ba05, bamax, tasa_viva_en_05 | El oráculo |
| Silero 12,0, 50,0 % | 4.2 | ba05 y bamax | El azar |
| Ningún puntaje de Silero en 0,75, oráculo de AST 0,15, E-PANNs 0,05, PANNs 0,80 | 4.2 | tasas por umbral, umax_cmf | La escala predicha |
| AST 74,4, E-PANNs 74,3, +17,5 [12,1, 23,0], +19,2 [14,8, 22,9] | 4.2 | baloso, gan_loso | El umbral por defecto y el oráculo |
| Silero +12,0 [−3,8, 20,0] | 4.2 | gan_loso | El cero |
| 72 a 75 % contra 87 a 91 % | 4.2 | bamax_cmf y bamax_cmfv | Entre definiciones |
| 46 a 48 % de los de TV, 99 a 100 % de las falsas alarmas | 4.3 | tasa_tv_en_umax_cmf, composición de falsos positivos | Ninguno |
| AUROC TV/B 0,71 a 0,85 | 4.3 | auroc_tv_nada | 0,5 |
| AUROC L/TV 0,64 a 0,71, PaSST 0,706 [0,578, 0,813], otros 0,58 a 0,61 | 4.3 | auroc_viva_tv | AUROC L/B |
| 35 a 50 % de TV en todo detector | 4.3 y figura | tasa_tv_en_umax_cmf | Las tasas en voz en vivo y en fondo |
| 34 a 54 % de TV perdidos con TV positiva | 4.3 | 1 − tasa_tv_en_umax_cmfv | Ninguno |

## Párrafos

| Lugar | Qué afirma | Qué lo justifica ahí | Bisagra con lo anterior |
| --- | --- | --- | --- |
| Resumen | La tarea y la casa con TV, por qué una cifra agregada no dice qué falla, el benchmark casi trivial, qué hacemos, un hallazgo por parte con su cifra, qué implica | Autocontenido, una cifra por parte con su referente | Abre |
| Intro 1 | Qué hace un VAD y dónde se usa, qué tiene de difícil una casa, y que la TV vuelve la clase positiva dependiente de la aplicación | Citas de VAD y de los trabajos que rechazan la voz de la TV | Abre, sitúa el área |
| Intro 2 | Hay detectores listos para usar de tres familias, un benchmark los evaluó con las dos definiciones y quedaron casi en el F1 trivial, una cifra que con tantos positivos dice poco | Citas de cada detector, Lipton, la cuenta de la prevalencia | Los detectores que se usarían en esa casa |
| Intro 3 | Que una decisión sea error depende del puntaje, el umbral y la definición, cada uno con su remedio, y las cifras agregadas los mezclan | La derivación precede a la clasificación | Responde por qué la cifra del párrafo 2 no dice qué falla |
| Intro 4 | La anotación separada da tres grupos y las definiciones difieren solo en los de TV, así que cada causa se mide donde actúa | Los conteos y la invariancia de la etiqueta en L/B | Cómo separar lo que el párrafo 3 dice que está mezclado |
| Intro 5 y RQ | Reanalizamos las decisiones guardadas, es exploratorio, umbral entre sesiones y bootstrap por segmento. Tres preguntas, cada una con qué querría decir cada respuesta | Por qué cada control | Cómo se hace lo que el párrafo 4 permite |
| Trabajo relacionado, RQ1 | Los etiquetadores se entrenaron y evaluaron sobre todas las clases (mAP), Dinkel los usó como maestros de un VAD, Koenecke encontró alucinaciones de Whisper. Sugiere que los etiquetadores pueden separar y que Whisper puede dar falsas alarmas, y RQ1 lo mide en una casa | Qué hizo cada uno y qué tomamos | Primera parte |
| Trabajo relacionado, RQ2 | Silero recomienda 0,5 y lo adoptamos para los etiquetadores, Lipton muestra que elegir umbral por F1 con muchos positivos degenera, Saerens corrige proporciones sin etiquetas, nosotros elegimos en otras sesiones con etiquetas | Qué tomamos y por qué no lo de Saerens | Segunda parte |
| Trabajo relacionado, RQ3 | Ding, Mallidi y Papayiannis construyen detectores nuevos para rechazar la TV. Ninguno mide cuánto del error de un detector listo para usar viene de la definición, y el benchmark que lo evaluó mezcló | El hueco | Tercera parte, cierra con lo que nadie hizo |
| Método, abordaje | Cada decisión abierta por su necesidad. BA en lugar de F1, tres umbrales, el umbral validado, la tasa de positivos por grupo, el bootstrap y el carácter exploratorio | Las preguntas | Viene de las preguntas |
| Método, datos y detectores | CHiME-Home y sus grupos, los ocho detectores con lo que dan, el puntaje de un etiquetador y la agregación por máximo | Por qué cada elección | Lo común |
| Método, medidas | 21 umbrales, AUROC trapezoidal, detectores de decisión dura, las dos transformaciones del pipeline, convenciones, bootstrap y código | Lo que hace falta para leer la tabla | Lo común |
| Resultados, RQ1 | Si los puntajes no separaran, AUROC cerca de 0,5. Los etiquetadores separan. Silero subestimado. Los de decisión dura separan mal y fallan distinto, con conjeturas y su prueba. Respuesta | Tabla 1 | Primera pregunta |
| Resultados, RQ2 | Si el umbral fuera bueno, BA en 0,5 cerca del oráculo. Pierden E-PANNs, AST y Silero, por causas distintas. El umbral validado recupera. Aun en el oráculo queda la diferencia entre definiciones, que nace en los de TV | Tabla 1 | La bisagra va a RQ3 |
| Resultados, RQ3 | Las falsas alarmas en el oráculo están en los de TV. AUROC TV/B dice que la TV sube los puntajes, AUROC L/TV dice que ningún umbral separa. La figura. Con TV positiva quedan pérdidas, conjetura de TV sin voz. Respuesta | Figura 1 | Viene de la diferencia entre definiciones |
| Conclusión | Una respuesta por pregunta, un control por respuesta, los límites no dichos antes | Las tres partes | Cierra |

**Fuera del cuerpo.** Las medidas que la tabla no muestra (BA en el umbral que maximiza el F1, el AUROC agregado por definición) no entran, porque no mueven el argumento y el contenido no las pide. No hay apéndice.

## Glosario del v1

El del v7 más lo que necesita el resto del cuerpo.

| Concepto | Término | Prohibidos en el cuerpo |
| --- | --- | --- |
| Voz de las personas presentes | live speech | real speech, human speech, in-person speech |
| La fuente «video game or TV» | TV audio, y su voz TV speech | media speech, broadcast speech |
| Los tres grupos | live-speech clips, TV clips, background clips | TV-only clips, non-speech clips |
| Qué voz cuenta como positiva | target definition, «with TV speech labelled negative/positive» | «when TV counts as speech» |
| Primera parte | discriminability, medida con el AUROC | separability |
| Segunda parte | threshold calibration | threshold placement, criterion |
| Tercera parte | target definition | TV problem |
| Las tres explicaciones de un error | causes of error | sources of error |
| Umbral 0,5 | default threshold | standard threshold |
| Umbral que maximiza la BA en los mismos fragmentos | oracle threshold | best threshold, optimal threshold |
| Umbral que maximiza la BA en las otras seis sesiones | cross-validated threshold (leave-one-session-out) | transferred threshold, LOSO threshold |
| Clasificador que dice voz en todo | all-positive baseline | always-speech classifier |
| Decisión de voz en un negativo | false alarm | false positive |
| Positivo que no se detecta | miss | false negative |
| Porcentaje de fragmentos que un detector llama voz | positive rate | speech rate |
| Los ocho | off-the-shelf speech detectors, detectors | systems, models |
| PANNs, E-PANNs, AST y PaSST | AudioSet taggers, taggers | sound classifiers |
| WebRTC VAD y los dos Whisper | hard-decision detectors | decision-only detectors |
| AUROC entre dos grupos | AUROC$_{\mathrm{L/B}}$, AUROC$_{\mathrm{L/TV}}$, AUROC$_{\mathrm{TV/B}}$ | |
| De dónde viene la voz | source information | |
| Grabaciones | recording sessions (7) y continuous segments (58) | segment para otra cosa |
