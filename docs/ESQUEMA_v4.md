# Esquema del v4, una frase por párrafo

Escrito el 28 de octubre de 2026 antes de redactar, a partir del comentario de Gabriel sobre el v3 («Ha mejorado, pero es poco claro, poco lineal», `docs/COMENTARIOS_GB_v3.md`) y de la pasada 0 de `docs/LECTURA_v4.md`, que lee el PDF del v3 de corrido. El v3 queda intacto. El contenido es el mismo (datos, cifras, tabla, figura y citas). Cambian la historia, el orden, los nombres de las partes y cada oración. El v4 se escribió desde este esquema y no desde el texto del v3.

## La historia en cinco oraciones

Escrita sin mirar el v3.

1. **El problema.** En una casa, un detector de voz listo para usar recibe la voz de las personas y la de la televisión, y en un benchmark público grabado en una casa ninguno de ocho detectores supera por más de 0,055 el F1 de responder «speech» a todo fragmento, cuente o no la TV como voz.
2. **Por qué le importa a un colega.** Esa cifra no dice si el detector no tiene evidencia de la voz, si su umbral está mal puesto o si responde a la voz de la TV que la etiqueta cuenta como no voz, y cada causa pide otro remedio (otro detector o datos para entrenar, un umbral puesto con grabaciones del lugar, información sobre la fuente).
3. **Qué se hizo.** Se reanalizan las decisiones por fragmento que guardó el benchmark y, como el corpus anota aparte la voz en vivo y la TV, cada causa se mide sobre los fragmentos en los que las otras dos no actúan.
4. **Qué se encontró.** Los cuatro etiquetadores de AudioSet ordenan la voz en vivo por encima del fondo (AUROC de 0,934 o más), el umbral por defecto les cuesta hasta 19 puntos de BA a dos de ellos y un umbral elegido en otras sesiones de la casa los recupera, y lo que queda son fragmentos con TV, que ningún detector separa de la voz en vivo (AUROC de 0,71 o menos).
5. **Qué cambia para quien lo lea.** Un F1 bajo en una casa no muestra que el detector no detecte la voz. Antes de comparar detectores hay que medir el ordenamiento entre fragmentos cuya etiqueta no depende de qué cuenta como voz, y contar aparte los errores sobre los que sí dependen, porque esos piden información sobre la fuente y no un detector mejor.

**Leída como un colega del área.** Entiende el problema en la primera oración, porque es una observación sobre lo que hacen los detectores y no una taxonomía. Le importa por la segunda, que dice qué haría distinto según la causa. La quinta le da un control que puede aplicar a otro corpus con una fuente ambigua de voz. Lo que todavía no sabía es que, para los etiquetadores, el F1 bajo es casi todo umbral y TV.

## Las partes

Las tres causas de la segunda oración, en el orden en que un fragmento las encuentra. Cambian los nombres respecto del v3. «Decision rule» pasa a **threshold**, porque lo único que se mide de la regla es el umbral. «Definition» pasa a **TV speech**, porque es lo que el lector ve y lo que el artículo mide. La idea general («clips whose label depends on what counts as speech») queda para la conclusión.

| Parte | Mecanismo | Huella de un error | Pregunta | Prueba | Subsección |
| --- | --- | --- | --- | --- | --- |
| Ranking | El puntaje del fragmento ordena los fragmentos con voz por encima de los que no la tienen | AUROC bajo entre voz en vivo y fondo, cuya etiqueta no depende de la TV | RQ1 | AUROC entre fragmentos de voz en vivo y de fondo, con intervalo por segmento | 4.1 Ranking (RQ1) |
| Threshold | El puntaje contra un umbral da «speech» o «no speech» | BA en 0,5 muy por debajo de la BA en el mejor umbral, con AUROC alto | RQ2 | BA en 0,5, en el mejor umbral y con el umbral transferido de las otras seis sesiones | 4.2 Threshold (RQ2) |
| TV speech | La etiqueta de voz en vivo cuenta la voz de la TV como negativa, y los puntajes suben con la voz de cualquier fuente | Falsas alarmas concentradas en los fragmentos con TV y sin voz en vivo, y AUROC bajo entre voz en vivo y esos fragmentos | RQ3 | Proporción de «speech» por grupo, composición de las falsas alarmas, AUROC entre voz en vivo y solo TV | 4.3 TV speech (RQ3) |

## A quién sigue la línea

El v3 cambiaba de sujeto en cada oración (los cuatro etiquetadores, dos etiquetadores y Silero VAD, los cinco detectores con puntaje, los tres que dan decisiones). En el v4 la línea sigue a los detectores mientras puedan seguir. Los ocho entran en RQ1. Los tres que solo dan decisiones salen ahí, porque no tienen umbral que mover y su ordenamiento ya es bajo. RQ2 sigue a los cinco con puntaje. RQ3 sigue a los cuatro etiquetadores, que son los únicos cuyo error restante se puede atribuir, y da el AUROC entre voz en vivo y solo TV de los ocho. El método nombra los dos subconjuntos una vez, y el final de RQ1 dice a quién sigue el resto.

## Convenciones dichas una sola vez

- Salvo que se diga otra cosa, BA, falsas alarmas y el mejor umbral se miden con la etiqueta de voz en vivo. Va en el método, y las oraciones de resultados dejan de repetirlo. La etiqueta de voz en vivo o TV aparece solo donde se usa (el puente de RQ2 y el último párrafo de RQ3).
- El reescalado del pipeline se cuenta una vez, en el método. En resultados aparece solo donde explica un número (el AUROC de Silero VAD y las pérdidas de Silero VAD y AST), con remisión a 3.3. En el resumen queda como una cláusula sobre uno de los dos etiquetadores.

## Párrafos

| Lugar | Qué afirma, en una oración | Bisagra con lo anterior |
| --- | --- | --- |
| Resumen | En una casa parte de la voz es de la TV, y en un benchmark ningún detector supera por más de 0,055 el F1 de responder siempre «speech», sin que eso diga por qué. Se reanalizan sus decisiones con la anotación separada de voz en vivo y TV. Los etiquetadores ordenan bien, el umbral por defecto cuesta 18 y 19 puntos a dos de ellos (a uno por el pipeline) y un umbral de otras sesiones lo recupera, y lo que queda son fragmentos con TV que ningún detector separa. Control final | Abre |
| Intro 1 | Los detectores listos para usar se usan sin reentrenar, en una casa parte de la voz es de la TV, y en el benchmark ninguno supera por más de 0,055 el F1 de responder siempre «speech» | Abre con el objeto y la observación |
| Intro 2 | Esa cifra no dice cuál de tres causas actúa, y cada una pide un remedio distinto | «Such figures do not say why» (la observación pide la pregunta) |
| Intro 3 | Como el corpus anota aparte voz en vivo y TV, sus fragmentos caen en tres grupos y cada causa se puede medir en los grupos donde las otras no actúan, con las decisiones guardadas | Responde cómo separar las causas que el párrafo anterior nombró |
| RQ1 a RQ3 | Una pregunta por causa, cada una con qué se compara y qué patrón la contesta | Salen del párrafo anterior |
| Trabajo relacionado, RQ1 | Nadie midió cómo ordenan la voz estos detectores en una casa. Lo más cercano (los autores de los etiquetadores, Dinkel, Koenecke) sugiere que los etiquetadores podrían ordenar mejor que los VAD | Abre la sección por la primera pregunta |
| Trabajo relacionado, RQ2 | Un umbral puesto para unos datos puede no servir en otros (Saerens). El benchmark eligió el umbral del mejor F1, que con casi todo positivo favorece responder siempre «speech» (Lipton). Silero recomienda 0,5, que usamos como umbral por defecto | Segunda causa |
| Trabajo relacionado, RQ3 | Los trabajos que tienen que ignorar parte de la voz agregan un modelo o información (Ding, Mallidi, Papayiannis). Los detectores listos para usar no la tienen. Ninguno evaluó detectores listos para usar con la anotación separada | Tercera causa, y cierra con lo que nadie hizo |
| Método, abordaje | Las medidas en el orden de las preguntas (AUROC entre grupos, BA en tres umbrales, proporción por grupo), la convención de la etiqueta, el intervalo por segmento y qué es nuevo y exploratorio | Abre el método desde las preguntas |
| Método, datos | El corpus, las sesiones y los segmentos, las dos etiquetas y los tres grupos con sus tamaños | Lo que el abordaje usa |
| Método, detectores | Qué produce cada uno, cinco con puntaje y tres con decisiones, cómo se pasa de cuadros a fragmento y cómo se calcula el AUROC con 21 umbrales | Sobre qué se mide |
| Método, pipeline | Dos elecciones del pipeline cambian la escala de Silero VAD y AST, y los resultados los describen tal como corrieron | Lo que el lector necesita para leer dos filas de la tabla |
| Resultados RQ1, 1 | Cómo leer la tabla y la figura. Los etiquetadores separan voz en vivo de fondo (0,934 a 0,985), Silero VAD menos y subestimado, los otros tres de 0,628 a 0,773 | Si los puntajes no tuvieran evidencia, no separarían estos grupos |
| Resultados RQ1, 2 | Por qué los tres detectores con decisiones quedan bajos. Respuesta a RQ1 y a quién sigue el resto | «The three detectors that output decisions err in different ways» |
| Resultados RQ2, 1 | La pérdida en 0,5 de cada detector con puntaje | Si el umbral estuviera mal puesto, la BA en 0,5 quedaría lejos del mejor umbral |
| Resultados RQ2, 2 | Por qué pierden Silero VAD y AST (pipeline) y E-PANNs (conjetura) | «Why is the default threshold so far off for these three?» |
| Resultados RQ2, 3 | El umbral transferido recupera la pérdida sin etiquetas de las grabaciones evaluadas | La pérdida tiene remedio |
| Resultados RQ2, 4 | Respuesta a RQ2. Aun en el mejor umbral los etiquetadores quedan en 72 a 75 contra 87 a 91 con la otra etiqueta, y la diferencia viene de los fragmentos solo TV | Puente a RQ3 |
| Resultados RQ3, 1 | Las falsas alarmas que quedan son fragmentos solo TV, que puntúan por encima del fondo | Si la TV causara lo que queda, veríamos esto |
| Resultados RQ3, 2 | Ningún detector ordena la voz en vivo por encima de la TV con AUROC mayor que 0,71, así que ningún umbral las separa | «Could a threshold separate them?» |
| Resultados RQ3, 3 | Con la TV contada como voz los etiquetadores siguen sin marcar de 34 a 54 % de los fragmentos solo TV (conjetura). Respuesta a RQ3 | «Counting TV as speech does not remove the errors either» |
| Conclusión 1 | Una respuesta por pregunta | Abre |
| Conclusión 2 | Dos controles | Salen de RQ1 y RQ3 |
| Conclusión 3 | Límites | |

## El esquema leído como una línea

Leído de corrido, la primera vez.
- Intro 1 a Intro 3 se lee como una línea. Observación, pregunta, cómo se contesta.
- Del trabajo relacionado de RQ2 al método había un hueco. El trabajo relacionado decía que el umbral transferido necesita etiquetas de la casa, y el lector todavía no sabía qué es una sesión. Se resolvió definiendo «recording sessions» en RQ2 de la introducción, con lo que es («other recording sessions of the same home»).
- El abordaje del método usaba los segmentos antes de que el párrafo de datos los definiera. Se resolvió diciendo en el mismo lugar qué son («the 58 continuous recordings from which the clips were cut»).
- En resultados la línea es la del v3, que funcionaba por dentro de cada subsección. Lo que cambia es que cada subsección abre con su prueba en una oración y no repite la huella entera, y que el final de RQ1 dice a quién sigue el resto.

Corregido, se lee como una versión corta del artículo, sin volver atrás.

## Lo que cambió en el esquema durante las pasadas

Las pasadas 1 a 3 no pidieron volver al esquema. Lo que encontraron estaba en bisagras, nombres y oraciones, y se arregló en el lugar. La pasada 5 (el largo) cambió dos filas.
- **RQ1 a RQ3.** Las preguntas ya no llevan su huella en una segunda oración. RQ1 queda como pregunta con sus dos ramas, y las huellas de RQ2 y RQ3 se dicen una sola vez, al abrir 4.2 y 4.3.
- **Método, abordaje.** Dice en una oración por pregunta qué se compara, en el orden RQ1, RQ2, RQ3, sin repetir para qué sirve cada medida, que ya dijo la introducción.

La pasada 4 (el revisor apurado) agregó una oración a la fila «Conclusión 1», la respuesta de conjunto. Para los etiquetadores, el F1 bajo viene de la voz de la TV y, en dos de ellos, del umbral.

## Cifras del cuerpo

Todas del v3, de `tools/salida/informe_partes.txt` y `tools/salida/informe_analisis.txt`, verificadas otra vez al escribir este esquema. La única cifra que el v3 no escribía como tal es la diferencia de 0,055 entre 0,861 y 0,806, dos valores que ya estaban en el v3. Es aritmética sobre ellos y no un dato nuevo.

## Glosario del v4

El del v3 (`docs/ESQUEMA_v1.md` con los cambios de `docs/ESQUEMA_v2.md`), con estos cambios.

| Concepto | Término | Prohibidos en el cuerpo |
| --- | --- | --- |
| Parte 2 | threshold (la parte), default, best y transferred threshold (los tres umbrales) | decision rule |
| Parte 3 | TV speech | definition como nombre de la parte |
| Subconjuntos | the taggers, the five detectors with scores, the three detectors that output decisions | |
