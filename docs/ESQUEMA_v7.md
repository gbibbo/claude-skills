# Esquema del resumen y la introducción del v7, una frase por párrafo

Escrito el 29 de octubre de 2026 antes de redactar, a partir de `docs/CONTENIDO.md` y de `docs/GENERO.md`. No hay versión anterior en esta carpeta. El alcance de esta prueba es el título, el resumen, las palabras clave y la introducción, así que el esquema del resto del cuerpo queda solo como lo que la introducción promete (las tres partes y sus preguntas).

## La historia en cinco oraciones

Escrita sin mirar nada, en palabras comunes.

1. **El problema.** Un benchmark publicado encontró que, en las grabaciones de una casa con televisor, ocho detectores de voz listos para usar casi no superan en F1 al clasificador que dice voz en todos los fragmentos, cuente o no la voz de la TV como voz, y esa cifra no dice por qué.
2. **Por qué le importa a un colega.** Un detector puede errar porque sus puntajes no separan la voz de lo demás, porque su umbral no corresponde a sus puntajes o porque responde a la voz de la TV que la etiqueta cuenta como negativa, y cada causa pide un remedio distinto, otro detector o datos del dominio, otro umbral o información sobre la fuente de la voz.
3. **Qué se hizo.** Se reanalizaron las decisiones por fragmento del benchmark aprovechando que el corpus anota por separado la voz de las personas presentes y la TV, y se midió cada causa en los fragmentos donde actúa.
4. **Qué se encontró.** Los etiquetadores de AudioSet separan muy bien la voz en vivo de los fragmentos sin voz ni TV, el umbral por defecto le cuesta mucho a tres detectores y un umbral elegido en las otras sesiones lo recupera, y lo que queda son casi solo falsas alarmas en fragmentos de TV, que ningún detector separa bien de la voz en vivo.
5. **Qué cambia.** Que un detector parezca inútil en una casa no quiere decir que no detecte la voz, y una evaluación que mide la separación en los fragmentos cuya etiqueta no depende de la definición, aparte de los errores en los que sí depende, dice qué remedio necesita cada detector.

**Leída como la leería un colega.** El problema se entiende si se dice por qué el F1 casi trivial no informa (la prevalencia, Lipton) y que eso es conocido, no un hallazgo. Le importa a quien elige un detector para una casa o lee una tabla de benchmark, porque los remedios cuestan muy distinto. La última oración le dice algo que no sabía, que detrás de cifras casi triviales los etiquetadores separan la voz en vivo con un AUROC de 0,93 o más, y le deja un procedimiento que vale para cualquier corpus en el que la clase positiva sea ambigua. Lo que no es nuevo, elegir el umbral en datos separados, no se vende como lección.

## Partes

No son etapas del detector. Son los tres elementos de los que depende que una decisión evaluada sea un error, el puntaje, el umbral que lo convierte en decisión y la definición que fija la etiqueta con la que se la compara. La tercera pertenece a la evaluación y el texto lo dice así.

| Parte | De dónde sale | Huella de un error en las medidas | Pregunta | Prueba | Expectativa | Resultados |
| --- | --- | --- | --- | --- | --- | --- |
| Discriminability | El puntaje no tiene información sobre la voz en vivo | AUROC bajo entre fragmentos con voz en vivo y de fondo, cuya etiqueta es la misma con las dos definiciones | RQ1 | AUROC L/B con bootstrap por segmentos | Exploratoria | 4.1 |
| Threshold calibration | El umbral no corresponde a la distribución de los puntajes | BA en el umbral por defecto por debajo de la BA en el oráculo, con el AUROC intacto | RQ2 | BA en 0,5, en el oráculo y en el umbral validado entre sesiones | Exploratoria | 4.2 |
| Target definition | La etiqueta cuenta como negativa una voz a la que el puntaje responde | Con la TV negativa, falsas alarmas concentradas en los fragmentos de TV y AUROC bajo entre voz en vivo y TV aunque el AUROC L/B sea alto | RQ3 | Parte de las falsas alarmas en TV, AUROC L/TV, tasa de positivos por grupo | Exploratoria | 4.3 |

## Espacio

| Sección | Columnas previstas | Columnas reales en el PDF |
| --- | --- | --- |
| Título y resumen | 0,45 | No se compila en esta prueba |
| Introducción | 1,0 | No se compila en esta prueba |

## Cifras del resumen y la introducción

| Cifra | Dónde va | De dónde sale | Referente |
| --- | --- | --- | --- |
| 0,055 de margen de F1 | Intro, párrafo 3 | `informe_partes.txt`, f1max_cmf de PaSST 0,861 menos 0,806 | El clasificador que dice voz siempre |
| 94,5 % de positivos y F1 0,972 | Intro, párrafo 3 | `informe_analisis.txt` | Lipton, una propiedad del F1 |
| 1314, 525 y 107 fragmentos | Intro, párrafo 4 | `informe_partes.txt` | Ninguno, describen el corpus |
| AUROC de al menos 0,93 | Resumen | auroc_viva_nada, el mínimo de los etiquetadores es 0,934 | El azar, 0,5 |
| Hasta 19 puntos de BA | Resumen | bamax_cmf menos ba05_cmf, E-PANNs 74,3 menos 55,1 | El umbral oráculo |
| AUROC de a lo sumo 0,71 | Resumen | auroc_viva_tv, el máximo es PaSST con 0,706 | El azar, 0,5 |
| 21 umbrales, siete sesiones y 58 segmentos | Intro, párrafo 5 | `informe_partes.txt` y CONTENIDO | Ninguno |

## Párrafos

| Lugar | Qué afirma | Qué lo justifica ahí | Bisagra con lo anterior |
| --- | --- | --- | --- |
| Resumen | Con la TV en la casa la clase positiva es ambigua, el F1 casi trivial del benchmark mezcla tres fuentes de error, el reanálisis por grupos las separa, los etiquetadores separan bien la voz en vivo, el umbral cuesta y se recupera, lo que queda es la TV, y medir aparte dice qué remedio hace falta | Autocontenido, cada cifra con su referente | Abre |
| Intro 1 | La detección de voz sin entrenamiento en el dominio se hace hoy con tres clases de modelos listos para usar, y los etiquetadores se evaluaron con la mAP sobre todas las clases, que no aísla la voz | Citas de cada modelo y de AudioSet | Abre, sitúa el área |
| Intro 2 | En una casa llega además la voz de la TV, que los dispositivos que responden a órdenes tienen que rechazar, así que si es positiva o no depende de la aplicación y una evaluación tiene que fijar una definición | Ding, Mallidi y Papayiannis | Lo que la casa le agrega a esos detectores |
| Intro 3 | El benchmark evaluó ocho de esos detectores en CHiME-Home con las dos definiciones y ninguno superó por más de 0,055 el F1 del clasificador que dice voz siempre, una cifra que con 94,5 % de positivos dice poco y que no muestra por qué erran, que puede ser por tres causas con remedios distintos | Lipton, la cuenta de la prevalencia | El benchmark usó justamente las dos definiciones del párrafo anterior |
| Intro 4 | La anotación separada de CHiME-Home divide los fragmentos en tres grupos, y las dos definiciones difieren solo en los de TV, así que cada causa se mide en los fragmentos donde actúa | Los conteos y la invariancia de la etiqueta en L/B | Responde «por qué» del párrafo anterior |
| Intro 5 | El artículo reanaliza las decisiones guardadas, es exploratorio, elige el umbral en las otras sesiones y saca los intervalos de un bootstrap por segmentos, y se ordena en tres preguntas | Por qué cada control (no ajustar sobre lo evaluado, fragmentos correlacionados) | Cómo se hace lo que el párrafo 4 hace posible |
| RQ1 a RQ3 | Una pregunta por parte, con qué se compara y qué querría decir cada respuesta | Las huellas del párrafo 4 | Cierran la introducción |

**Cambio después de la primera lectura.** Intro 1 e Intro 2 quedaron en un solo párrafo, el escenario, porque la frase sobre la mAP de los etiquetadores salió por largo y lo que quedaba de Intro 1 era una oración suelta. Desde ahí la numeración de `LECTURA_v7.md` es la del texto final (P1 a P5 y las tres preguntas).

**Fuera de la introducción.** Las transformaciones del pipeline sobre Silero VAD y AST, los detectores que solo dan decisiones y las conjeturas sobre Whisper van al método y a los resultados. El trabajo relacionado (Dinkel, Koenecke, Saerens) va a su sección. Ningún resultado propio va en la introducción.

**Leído de corrido.** Hay detectores listos para usar. En una casa la TV vuelve ambigua la clase positiva. Un benchmark con las dos definiciones dio cifras casi triviales, que no dicen cuál de tres causas actúa. La anotación separada permite medir cada una donde actúa. Lo hacemos así, con estos controles, y preguntamos esto. Es una línea. El párrafo 1 y el 2 podrían unirse, pero hacen dos cosas distintas (qué detectores hay, qué agrega la casa), y se dejan separados mientras entre en el espacio.

## Glosario del v7

| Concepto | Término | Prohibidos en el cuerpo |
| --- | --- | --- |
| La voz de las personas presentes (niños, hombre adulto, mujer adulta en CHiME-Home) | live speech | real speech, human speech, in-person speech |
| La fuente «video game or TV» de CHiME-Home | television (TV) audio, y su voz TV speech | media speech, broadcast speech, reproduced speech |
| Los tres grupos | live-speech clips (1314, con o sin TV), TV clips (525, TV sin voz en vivo), background clips (107, ni una ni otra) | TV-only clips, non-speech clips, silence, other household sounds como nombre del grupo |
| Qué voz cuenta como positiva | target definition, y cada una se dice «with TV speech labelled negative» o «labelled positive» | «when TV counts as speech», «TV as speech» |
| Primera parte | discriminability, medida con el AUROC | separability, ranking |
| Segunda parte | threshold calibration | threshold placement, criterion |
| Tercera parte | target definition | TV problem, TV speech como nombre de la parte |
| Umbral 0,5 | default threshold | standard threshold |
| Umbral que maximiza la BA en los mismos fragmentos | oracle threshold | best threshold, optimal threshold |
| Umbral que maximiza la BA en las otras seis sesiones | cross-validated threshold, elegido por leave-one-session-out cross-validation | transferred threshold, LOSO threshold |
| Clasificador que dice voz en todo fragmento | all-positive baseline | constant answer, always-speech classifier |
| Decisión de voz en un fragmento negativo | false alarm | false positive |
| Los ocho | off-the-shelf speech detectors, o detectors | systems, models (para los ocho) |
| PANNs, E-PANNs, AST y PaSST | AudioSet taggers, o taggers | AudioSet models, sound classifiers |
| Información sobre de dónde viene la voz | source information, o information about the source of the speech la primera vez | Ninguno |
| Las tres explicaciones de un error | causes of error (cambiado en la lectura, ver `LECTURA_v7.md`) | sources of error, porque «source» ya nombra la fuente de la voz |
