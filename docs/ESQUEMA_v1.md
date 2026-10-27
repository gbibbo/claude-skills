# Esquema del cuerpo del v1, una frase por párrafo

Escrito el 27 de octubre de 2026 antes de redactar, a partir de los resultados recalculados con `tools/analisis.py` y `tools/analisis_partes.py` (salidas en `tools/salida/`). No hay versión anterior ni comentarios. Los números que el esquema cita son los de esas salidas.

## Cómo salieron las partes

El benchmark informa F1 en el mejor umbral para dos etiquetas. Al recalcularlo aparecieron tres hechos. Con TV contada como voz, el mejor F1 de todos los detectores con puntaje es el de responder «speech» a todo fragmento (0.972). La etiqueta de voz en vivo deja como negativos 632 fragmentos, de los cuales 525 tienen TV. Y el umbral de 0.5 deja a Silero respondiendo «speech» a todo. Esos tres hechos tocan tres pasos distintos del camino que recorre un fragmento hasta la medida, y de ahí salen las partes.

## Partes

| Parte | Mecanismo del que sale | Huella de un error en las medidas | Pregunta | Prueba | Hipótesis | Subsección de resultados |
| --- | --- | --- | --- | --- | --- | --- |
| Ordenamiento | El detector da un puntaje de voz por cuadro o por fragmento, y el máximo sobre los cuadros es el puntaje del fragmento | AUROC bajo aun entre fragmentos con voz en vivo y fragmentos de fondo, que no dependen de la definición. Errores en todos los grupos | RQ1 | AUROC entre voz en vivo y fondo, con intervalo por segmento | Sin hipótesis previa (exploratorio). Expectativa declarada, los etiquetadores de AudioSet ordenan bien porque se entrenaron con clases de voz | 4.1 Ranking (RQ1) |
| Regla de decisión | El puntaje del fragmento contra un umbral da «speech» o «no speech» | BA en el umbral por defecto muy por debajo de la BA en el mejor umbral, con el AUROC intacto. Proporción de «speech» lejos de la de fragmentos con voz. Un umbral elegido en otras sesiones lo corrige | RQ2 | BA en 0.5, en el mejor umbral y con el umbral transferido de las otras seis sesiones. F1 en su mejor umbral como contraste | Exploratorio | 4.2 Decision rule (RQ2) |
| Definición | La decisión se compara con una etiqueta que fija qué cuenta como voz | Errores concentrados en los fragmentos cuya etiqueta depende de la definición (solo TV). El AUROC cambia con la etiqueta y los puntajes no | RQ3 | Proporción de «speech» por grupo, composición de las falsas alarmas, AUROC entre voz en vivo y solo TV y entre solo TV y fondo | Exploratorio | 4.3 Definition (RQ3) |

Lo común (datos, detectores, BA, AUROC y bootstrap) va en el método y no cuenta como parte.

## Párrafos

| Lugar | Qué afirma | Qué lo justifica ahí | Bisagra con lo anterior |
| --- | --- | --- | --- |
| Resumen | Necesidad, hueco con tres ramas, qué se hizo, un resultado por parte con su causa, instrucción | Cada cifra con lo que compara (AUROC 0.985 entre voz en vivo y otros sonidos, 18 a 19 puntos de BA perdidos en 0.5) | Abre |
| Intro 1 | Un dispositivo en una casa tiene que saber cuándo habla una persona, y en una casa responder «speech» siempre empata con el mejor de ocho detectores cuando la TV cuenta como voz. No se sabe si no oyen la voz, si la convierten mal en decisión o si se los juzga con una definición que no pueden seguir, y cada rama pide un remedio distinto | El hecho del F1 trivial se cuenta por lo que hacen los sistemas y con su referente (0.81 y 0.97 de responder siempre «speech») | Abre |
| Intro 2 | Una detección por fragmento pasa por tres pasos, puntaje y su ordenamiento, regla de decisión, comparación con una definición, y cada uno deja una huella distinta | Cada paso definido por lo que entra y sale. Las huellas antes de las preguntas | Abre con la afirmación de los tres pasos |
| Intro 3 y RQ | Se ubica la falla sin reentrenar, con un corpus doméstico con dos etiquetas y las decisiones guardadas de ocho detectores. El control decisivo es medir el ordenamiento solo entre fragmentos cuya etiqueta no depende de la TV. Tres preguntas con sus ramas | Las huellas del párrafo anterior dicen qué medida contesta cada pregunta | «To locate the failure…» |
| Trabajo relacionado, Ranking (RQ1) | Los detectores listos para usar vienen de tres tradiciones y ninguna se evaluó en una casa con TV. Los etiquetadores se entrenaron con clases de voz, así que podrían ordenar bien, y eso prueba RQ1 | Qué es y qué informó cada trabajo (WebRTC con mezclas gaussianas, Silero, Whisper con alucinaciones según Koenecke, PANNs, E-PANNs, AST, PaSST, Dinkel) | Abre la sección |
| Trabajo relacionado, Decision rule (RQ2) | La decisión depende del umbral y su mejor valor depende de las probabilidades a priori y de la escala del puntaje. F1 premia responder siempre positivo (Lipton). Por eso BA y umbral transferido, y RQ2 mide cuánto se pierde en 0.5 | Saerens y Lipton con lo que encontraron | «A score becomes a decision only through a threshold» |
| Trabajo relacionado, Definition (RQ3) | En una casa no toda la voz es de una persona presente. Personal VAD, Mallidi y Papayiannis estrechan la definición y agregan un modelo o información para seguirla. Los detectores listos para usar no la tienen, y RQ3 prueba si sus errores caen en la TV. Cierre con lo que ningún trabajo hace | Cada trabajo con qué hizo y qué encontró | «Even a detector that ranks well…» |
| Método, abordaje | Las tres preguntas piden cuatro decisiones. Grupos por las dos etiquetas para medir el ordenamiento sin depender de la TV. BA en tres umbrales junto al AUROC para separar regla y ordenamiento. Proporción de «speech» por grupo para ver dónde caen los errores. Bootstrap por segmento. Todo exploratorio | Cada decisión abre por su necesidad | Abre el método |
| Método, datos | CHiME-Home, 1946 fragmentos, dos etiquetas, tres grupos con sus tamaños, siete sesiones y 58 segmentos | Glosa del corpus y por qué sirve (una casa real con TV y anotación por fuente) | «The corpus…» |
| Método, detectores | Ocho detectores en tres familias, cada uno con qué produce. Puntaje del fragmento como máximo sobre cuadros, 21 umbrales. WebRTC y Whisper dan decisiones y tienen un solo punto de operación | Glosa de cada detector y su tamaño verificado | «Each detector…» |
| Resultados, Ranking (RQ1) | Si no oyeran la voz, no separarían voz en vivo de fondo. Los etiquetadores la separan casi perfecto. Silero, Whisper y WebRTC menos, con causas (regla de cualquier cuadro, transcripción ausente, alucinación). Respuesta a RQ1 | AUROC con intervalo y proporciones de la figura 1 | Abre |
| Resultados, Decision rule (RQ2) | Si la regla estuviera bien puesta, BA en 0.5 ≈ BA en el mejor umbral. PANNs sí, AST y E-PANNs pierden 18 y 19 puntos, Silero cae al azar. Causa, la escala del puntaje (segunda logística de Silero, softmax de AST, salida por fragmento de E-PANNs como hipótesis). El umbral transferido de otras sesiones lo recupera. F1 elige responder siempre «speech». Respuesta y bisagra hacia la TV | Tabla 1 y cifras de umbrales | «Since the taggers rank well, their failures…» |
| Resultados, Definition (RQ3) | Si la TV causara los errores restantes, las falsas alarmas serían de TV y la TV quedaría por encima del fondo. Las dos cosas pasan. Voz en vivo y TV no se separan con ningún umbral. Con TV como voz, los detectores todavía pierden fragmentos de TV, conjetura de TV sin voz. Respuesta | Figura 1, conteo de falsas alarmas, AUROC entre grupos | «Yet even at their best threshold…» |
| Conclusión 1 | Una respuesta por pregunta | Resultados | Abre |
| Conclusión 2 | Un control por respuesta, en imperativo, con su momento y su porqué | Respuestas | |
| Conclusión 3 | Límites que no se dijeron donde aplicaban | | |

**Cambio durante la redacción.** Para entrar en las páginas, Datos y Detectores quedaron en una sola subsección, «Data and detectors» (paso 4 del orden de recorte).

**Fuera del cuerpo.** El factor de tiempo real (confundido porque PANNs carga el modelo en cada archivo), el F1 por detector y las curvas de precisión y exhaustividad, la eficiencia por parámetro del benchmark, los resultados de MUSAN (sin etiquetas en el repositorio), Qwen2-Audio y Pengi (no corrieron como modelos, PREGUNTAS 8) y los umbrales elegidos en cada sesión. No hay apéndice en el v1.

## Figura y tabla

- **Figura 1** (una columna). Para cada detector, la proporción de fragmentos a los que responde «speech» en cada grupo (fondo, solo TV, voz en vivo), en su mejor umbral bajo la etiqueta de voz en vivo. Título con la conclusión. La leyenda define los tres grupos y el mejor umbral.
- **Tabla 1** (una columna). Por detector, AUROC entre voz en vivo y fondo (RQ1), BA en 0.5, con umbral transferido y en el mejor umbral bajo la etiqueta de voz en vivo (RQ2), AUROC entre voz en vivo y solo TV y BA en el mejor umbral bajo la etiqueta con TV (RQ3). La leyenda define cada columna.

## Glosario del v1

| Concepto | Término | Prohibidos en el cuerpo |
| --- | --- | --- |
| Unidad de 4 s que se clasifica | clip | chunk, file |
| Tramo continuo de grabación (sufijo `.s<N>`) | recording segment | |
| Fecha y hora de grabación | session | |
| Cada uno de los ocho sistemas | detector | system, VAD model |
| WebRTC VAD y Silero VAD | VAD | |
| Whisper tiny y small | recogniser | ASR model |
| PANNs, E-PANNs, AST, PaSST | tagger | |
| Etiqueta CMF | live-speech label | CMF, scenario |
| Etiqueta CMFV | live-or-TV label | CMFV, vocal content |
| Grupos | live-speech clips, TV-only clips, background clips | non-speech clips |
| Parte 1 | ranking | discrimination, separability |
| Parte 2 | decision rule | criterion |
| Parte 3 | definition (of speech) | target |
| Umbral 0.5 | default threshold | standard threshold |
| Umbral elegido sobre los mismos fragmentos | best threshold | oracle, optimal threshold |
| Umbral elegido en las otras seis sesiones | transferred threshold | cross-validated threshold |
| Exactitud balanceada | balanced accuracy (BA) | |
| Área bajo la curva ROC | AUROC | AUC, ROC-AUC |
| Respuesta del detector | "speech" entre comillas | |

Con `control_tex.py` se cuentan ranking, decision rule, definition, live-speech label, live-or-TV label, TV-only clips, background clips, best threshold, transferred threshold, default threshold.
