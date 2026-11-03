# Esquema del cuerpo del v1, una frase por párrafo

Escrito el 3 de noviembre de 2026 antes de redactar, a partir de `docs/CONTENIDO.md`, `docs/GENERO.md` y `docs/ESQUEMA_v7.md`. No hay versión anterior en esta carpeta. El título, el resumen y la introducción parten del esquema del v7, con dos cambios que pide la pasada de aperturas de la skill. La primera oración del resumen sitúa la tarea antes de la ambigüedad de la TV, y el benchmark baja de la segunda oración a la tercera. La introducción abre con la tarea y sus detectores antes de lo técnico. El resto del cuerpo es nuevo.

## La historia en cinco oraciones

Escrita sin mirar nada, en palabras comunes.

1. **El problema.** Los detectores de voz listos para usar se aplican en casas donde también suena una TV, y un benchmark publicado encontró que en las grabaciones de una casa ninguno de ocho supera de forma apreciable en F1 al clasificador que dice voz siempre, cuente o no la TV como voz. Esa cifra no dice por qué.
2. **Por qué le importa a un colega.** Un detector puede errar porque sus puntajes no separan la voz del resto, porque su umbral no corresponde a sus puntajes o porque responde a la voz de la TV que la etiqueta cuenta como negativa. Cada causa pide un remedio de costo muy distinto, otro detector o datos de la casa, otro umbral o información sobre la fuente de la voz.
3. **Qué se hizo.** Se reanalizaron las decisiones por fragmento del benchmark aprovechando que el corpus anota por separado la voz de las personas y la TV, y se midió cada causa en los fragmentos donde actúa.
4. **Qué se encontró.** Los etiquetadores separan muy bien la voz en vivo de los fragmentos sin voz ni TV. El umbral por defecto le cuesta mucho a tres detectores y un umbral elegido en las otras sesiones lo recupera. Lo que queda son casi solo falsas alarmas en fragmentos de TV, que ningún detector separa bien de la voz en vivo.
5. **Qué cambia.** Una cifra casi trivial no quiere decir que el detector no detecte la voz, y medir la separación en los fragmentos cuya etiqueta no depende de la definición, aparte de los errores donde sí depende, dice qué remedio necesita cada detector.

**Leída como la leería un colega.** Entiende el problema si se le dice por qué un F1 casi trivial no informa (la prevalencia, Lipton) y que eso es conocido. Le importa a quien elige un detector para una casa o lee una tabla de benchmark, porque los remedios cuestan muy distinto. La última oración le dice algo que no sabía, que detrás de cifras casi triviales hay etiquetadores con un AUROC de 0,93 o más, y le deja un procedimiento que sirve en cualquier corpus donde la clase positiva es ambigua. Elegir el umbral en datos separados no es nuevo y no se vende como lección.

## Partes

No son etapas del detector. Son los tres elementos de los que depende que una decisión evaluada sea un error, el puntaje, el umbral que lo vuelve decisión y la definición que fija la etiqueta con la que se la compara. La tercera pertenece a la evaluación y el texto lo dice.

| Parte | Mecanismo del que sale | Huella de un error en las medidas | Pregunta | Prueba | Expectativa | Subsección |
| --- | --- | --- | --- | --- | --- | --- |
| Discriminability | El puntaje no tiene información sobre la voz en vivo | AUROC bajo entre voz en vivo y fondo, cuya etiqueta no depende de la definición | RQ1 | AUROC L/B con bootstrap por segmentos | Exploratoria | 4.1 |
| Threshold calibration | El umbral no corresponde a la distribución de los puntajes | BA en el umbral por defecto por debajo de la BA oráculo, con el AUROC intacto | RQ2 | BA en 0,5, en el oráculo y en el umbral validado entre sesiones | Exploratoria | 4.2 |
| Target definition | La etiqueta cuenta como negativa una voz a la que el puntaje responde | Con la TV negativa, falsas alarmas concentradas en TV y AUROC L/TV bajo aunque el L/B sea alto | RQ3 | Parte de las falsas alarmas en TV, AUROC L/TV, tasa de positivos por grupo | Exploratoria | 4.3 |

## Espacio

| Sección | Columnas previstas | Columnas reales en el PDF |
| --- | --- | --- |
| Título y resumen | 0,5 | 0,6 en el v5 |
| Introducción | 1,1 | 1,4 |
| Trabajo relacionado | 0,6 | 0,8 |
| Método | 1,3 | 1,4 |
| Resultados, con tabla y figura | 3,0 | 2,9 |
| Conclusión | 0,5 | 0,5 |
| Total | 7,0 de 8 | 7,6 de 8, las referencias empiezan en la cuarta página |

## Cifras del cuerpo

| Cifra | Dónde va | Salida que la produce | Referente |
| --- | --- | --- | --- |
| AUROC de al menos 0,93, hasta 19 puntos, AUROC de a lo sumo 0,71 | Resumen | `informe_partes.txt` (auroc_viva_nada, gan_loso y ba05 contra bamax, auroc_viva_tv) | Azar 0,5, el oráculo |
| Margen de 0,055 en F1, 94,5 % y F1 0,972 | Intro 2 | `informe_analisis.txt`, f1max_cmf de PaSST | El clasificador que dice voz siempre |
| 1314, 525 y 107 fragmentos | Intro 3 | `informe_partes.txt` | Describen el corpus |
| 1946 fragmentos, 4 s, 16 kHz, siete sesiones, 58 segmentos, 21 umbrales, 2000 remuestreos | Método | `informe_analisis.txt`, CONTENIDO | Ninguno |
| Rango [0,50, 0,73] de Silero y los cuatro umbrales | Método | CONTENIDO, `MATERIAL.md` | El umbral por defecto |
| AUROC L/B por detector, 83 a 90 % y 3 %, 42 %, 43 %, 19 y 3 % | 4.1 y tabla | `informe_partes.txt` | Azar, la regla trivial |
| Pérdidas en 0,5, umbrales oráculo, ganancias validadas con intervalo | 4.2 y tabla | `informe_partes.txt` | El oráculo |
| 72 a 75 % contra 87 a 91 % | Final de 4.2 | bamax_cmf y bamax_cmfv | Las dos definiciones |
| 46 a 48 %, 99 a 100 %, 0,71 a 0,85, 0,64 a 0,71, 35 a 50 %, 34 a 54 % | 4.3, tabla y figura | `informe_partes.txt` | Azar, el grupo de fondo |

## Párrafos

| Lugar | Qué afirma | Qué lo justifica ahí | Bisagra con lo anterior |
| --- | --- | --- | --- |
| Resumen | Los detectores listos para usar no necesitan datos de la casa. En una casa la TV vuelve ambigua la clase positiva. Un benchmark dio cifras casi triviales que no dicen por qué. Medimos tres causas por separado con la anotación separada. Los etiquetadores separan, el umbral cuesta y se recupera, lo que queda es la TV. Medir aparte dice qué remedio hace falta | Autocontenido, tres cifras con su referente | Abre |
| Intro 1 | Desde el v6 abre por los sistemas donde importa. Los dispositivos que responden a órdenes deben actuar sobre la voz de las personas y no sobre la de la TV, otras aplicaciones no, así que la evaluación fija una definición. Después, las tres clases de detectores listos para usar | Ding, Mallidi y Papayiannis, y las citas de cada detector | Abre, sitúa el área desde un ángulo distinto del resumen, que abre por los detectores (comentario de Gabriel sobre el v5) |
| Intro 2 | El benchmark evaluó ocho detectores en CHiME-Home con las dos definiciones y ninguno superó por más de 0,055 el F1 del clasificador que dice voz siempre. Con 94,5 % de positivos eso es esperable (Lipton) y no dice por qué erran, que puede ser por tres causas con remedios distintos | La cuenta de la prevalencia y Lipton | El benchmark usó justo las dos definiciones del párrafo anterior |
| Intro 3 | La anotación separada divide los fragmentos en tres grupos y las definiciones difieren solo en los de TV, así que cada causa se mide en los fragmentos donde actúa. Desde el v6 sin las huellas en las métricas, que pasaron al método | Los conteos y la invariancia de la etiqueta en L/B | Responde el «por qué» del párrafo anterior |
| Intro 4 y RQ | Las decisiones guardadas permiten comparar los grupos sin volver a correr los detectores, y eso lleva a una pregunta por causa, una sola cada una desde el v6 | Lo que permite el párrafo 3 | Cómo se hace lo que el párrafo 3 hace posible |
| Trabajo relacionado, RQ1 | Los etiquetadores se evaluaron con la mAP sobre todas las clases, Dinkel usó etiquetas de AudioSet para un VAD, Koenecke encontró alucinaciones de Whisper. Ninguno dice cuánto separa un detector listo para usar la voz en una casa | Lo que hizo cada uno | Abre por la primera parte |
| Trabajo relacionado, RQ2 | Silero recomienda 0,5. Saerens corrige probabilidades por cambio de proporciones sin etiquetas, y acá se elige el umbral en otras sesiones | Lo que hizo cada uno y en qué se diferencia | La segunda parte |
| Trabajo relacionado, RQ3 | Ding, Mallidi y Papayiannis dan información sobre la fuente por inscripción, por dirección o con un detector de medios. Ninguno evalúa detectores listos para usar con la anotación separada, y el benchmark mezcló separación y TV | Lo que hizo cada uno | La tercera parte y lo que nadie hizo |
| Método, datos y detectores | CHiME-Home, los ocho detectores con lo que da cada uno, el puntaje de voz de un etiquetador, la agregación por máximo, los 21 umbrales, los detectores con solo decisiones, y las dos transformaciones del pipeline | Lo que se midió | Lo común a las tres partes |
| Método, medidas | Una medida por parte, cada una abierta por su necesidad y, desde el v6, con la huella que deja en las métricas el error de esa parte. BA en lugar de F1, los tres umbrales, el bootstrap por segmentos y el carácter exploratorio | Por qué cada control | Cómo se contesta cada pregunta |
| Resultados 4.1 | Si los puntajes no tuvieran información, el AUROC L/B estaría cerca de 0,5. Los etiquetadores separan, Silero menos y probablemente subestimado, los de solo decisiones separan mal y por causas distintas | Tabla, columna RQ1 | Abre por la primera parte |
| Resultados 4.2 | Si el umbral fallara, la BA en 0,5 caería con el AUROC alto. Cae en tres detectores por causas distintas, y el umbral validado lo recupera. Aun en el oráculo la BA queda en 72 a 75 % contra 87 a 91 % con la TV positiva, y la diferencia nace en los fragmentos de TV | Tabla, columnas RQ2 | Los etiquetadores separan, así que el umbral es lo siguiente |
| Resultados 4.3 | Las falsas alarmas que quedan caen en la TV, la TV sube los puntajes y ninguna regla separa la voz en vivo de la TV. Con la TV positiva se pierden fragmentos de TV, probablemente sin voz | Tabla, columnas RQ3, y figura | La diferencia que dejó 4.2 |
| Conclusión 1 | Una respuesta por pregunta | Las tres subsecciones | Cierra |
| Conclusión 2 | Un control por respuesta, para quien evalúa detectores | Lo que cada respuesta enseña | |
| Conclusión 3 | Los límites que no se dijeron donde aplican | | |

**Fuera del cuerpo.** No hay apéndice. La BA validada de PANNs por debajo de la del umbral por defecto queda en la tabla sin comentario, porque no mueve el argumento.

**Leído de corrido.** Los detectores listos para usar sirven en una casa sin datos propios. La TV vuelve ambigua la clase positiva. Un benchmark con las dos definiciones dio cifras casi triviales que no dicen cuál de tres causas actúa. La anotación separada permite medir cada una donde actúa, y de ahí salen tres preguntas. Los antecedentes de cada parte dejan abierta su pregunta. Se mide así. Los etiquetadores separan, el umbral cuesta y se recupera, y lo que queda es la TV. Cada respuesta deja un control. Es una línea.

## Glosario del v1

| Concepto | Término | Prohibidos en el cuerpo |
| --- | --- | --- |
| La voz de las personas presentes | live speech | real speech, human speech |
| La fuente «video game or TV» | television (TV) audio, y su voz TV speech | media speech, broadcast speech |
| Los tres grupos | live-speech clips (1314, con o sin TV), TV clips (525, TV sin voz en vivo), background clips (107, ni una ni otra) | TV-only clips, non-speech clips, silence |
| Qué voz cuenta como positiva | target definition, y cada una «with TV audio labelled negative» o «labelled positive» | «when TV counts as speech», «TV as speech» |
| Primera parte | discriminability | separability, ranking |
| Segunda parte | threshold calibration | threshold placement, criterion |
| Tercera parte | target definition | TV problem |
| Umbral 0,5 | default threshold | standard threshold |
| Umbral que maximiza la BA en los mismos fragmentos | oracle threshold | best threshold, optimal threshold |
| Umbral que maximiza la BA en las otras seis sesiones | cross-validated threshold, por leave-one-session-out cross-validation | transferred threshold, LOSO threshold |
| Clasificador que dice voz en todo fragmento | all-positive baseline | always-speech classifier |
| Decisión de voz en un fragmento negativo | false alarm | false positive |
| Porcentaje de fragmentos de un grupo clasificados como voz | positive rate | detection rate para la TV |
| Los ocho | off-the-shelf speech detectors, o detectors | systems |
| PANNs, E-PANNs, AST y PaSST | AudioSet taggers, o taggers | sound classifiers |
| WebRTC VAD y los dos Whisper | detectors that output only decisions, y después decision-only detectors | binary detectors |
| Información sobre de dónde viene la voz | source information | Ninguno |
| Las tres explicaciones de un error | causes of error | sources of error, porque «source» nombra la fuente de la voz |
