# Revisión de la versión entregada (v13)

Leído entero el 4 de noviembre de 2026, de corrido, en el PDF del v11, como lo leería un revisor exigente de ICASSP y como lo va a leer Gabriel, sin una lista en la mano. Lo escribió y lo leyó la misma sesión, un escritor sin contexto previo que siguió `redactar-articulo/SKILL.md`. La lectura encontró tres defectos chicos que el v12 corrige («although» donde la lógica pide «yet», «evaluated» dos veces seguidas, y el cierre del párrafo de RQ3 en el trabajo relacionado, que hablaba de error cuando la pregunta es por las falsas alarmas). Ese cierre dejó una línea corta («for.»), y el v13 lo reescribe como «RQ3 measures how many of the detectors' false alarms fall on TV clips». El resto de esta revisión vale para el v13, que es el v11 con esos cambios, y se controló en su PDF.

## Veredicto

Se entiende y se sigue como una línea. El problema (una cifra agregada que no dice por qué yerran los detectores) lleva a tres fuentes de error derivadas del camino de una decisión, la anotación separada las aísla, cada pregunta se contesta al final de su sección y la conclusión vuelve a las tres con un control cada una. Suena a un colega del área. Lo más débil es la densidad de cifras en los resultados, que viene del contenido fijo, y que dos de los ocho detectores se midieron a través de transformaciones del pipeline del propio benchmark.

## Lo que funciona

- **Las aperturas.** La primera oración del resumen nombra la tarea, dice dónde importa y qué exige. La segunda da el hueco en general, sin cifras ni el resultado del benchmark. La introducción abre desde otro lugar, el papel del detector en los sistemas que lo usan, con citas, y llega a la casa y a la TV en su propio orden.
- **El título pregunta y el resumen responde.** Los etiquetadores discriminan bien, a dos de ellos el umbral por defecto les cuesta BA que otras sesiones recuperan, y sus falsas alarmas caen en la TV. La conclusión da la misma respuesta con la misma fuerza y sin cifras.
- **Las tres partes salen del mecanismo.** Puntaje, umbral y comparación con la etiqueta, y el texto no llama etapa del detector a la tercera. Los nombres (discrimination, decision threshold, speech source) se mantienen de la introducción a la conclusión, en el trabajo relacionado, el método, los encabezados de resultados y la tabla.
- **Cada resultado lleva su causa y su fuerza.** Las causas medidas van como evidencia y las demás con «we conjecture», «probably» o «possibly», con la prueba que las separaría.
- **Los epígrafes se leen solos.** El de la tabla define cada columna y cada marca, y el título de la figura dice la conclusión.
- **Los controles de la conclusión, aplicados al propio caso, llevan a su conclusión.** El primero no reemplaza a los etiquetadores, el segundo señala a E-PANNs y AST, y el tercero lleva las falsas alarmas a la TV.

## Lo que no, y por qué

1. **Los resultados 4.1 y 4.2 son densos.** En 4.2 el lector cruza unas quince cifras en cuatro párrafos. *Causa.* El contenido es fijo y no admite apéndice, así que las ramas laterales (el cálculo por cuadro de WebRTC VAD, las conjeturas sobre Whisper, la conjetura de la TV sin voz) se quedan en el cuerpo. La pasada del largo las habría sacado. Se las dejó en pocas oraciones y con su fuerza de conjetura.
2. **Silero VAD y AST se miden con el pipeline del benchmark, que les cambia la escala.** Un revisor va a preguntar por qué no se volvió a correr. *Causa.* Solo están las decisiones guardadas. El texto lo dice en el método y en cada resultado afectado, y aclara que esas cifras no describen a los detectores publicados. Es la pregunta 4 de `docs/PREGUNTAS.md`.
3. **Silero VAD queda sin respuesta en RQ1.** La respuesta habla de los etiquetadores y de los tres detectores que solo dan decisiones. *Causa.* El registro dice que su 0,801 probablemente está subestimado, y afirmar que discrimina bien o mal sería agrandar el resultado. Es honesto, y un lector puede echarlo en falta.
4. **El umbral validado empeora a PANNs** (69,5 contra 71,1 % en la tabla). El texto dice que recupera la pérdida de E-PANNs y AST, que es cierto, y no comenta PANNs. Un revisor que lea la tabla puede preguntarlo. No se agregó porque el contenido no lo trae como resultado.
5. **La tabla flota al pie del método.** Se imprime arriba de la página 3, antes del párrafo de resultados que la presenta. El epígrafe define todos sus términos, así que se lee sola.
6. **Las referencias al benchmark y al código son marcas rojas** (`\todo{cita del benchmark}` y `\todo{enlace anónimo}`), como pide la ficha para el doble ciego.

## Lo que se leyó y cómo

Nueve pasadas sobre el PDF compilado (aperturas y título, la línea, lo que el lector tiene, cada oración en serio, una idea en un lugar, cada enunciado se explica a sí mismo, el lenguaje del área, el revisor apurado y el largo), cada una anotada en `docs/LECTURA.md` con las causas. Un lector en frío leyó solo el título y las dos primeras oraciones del resumen, y sus cinco observaciones cambiaron el título y las dos oraciones. El jurado y el lector apurado en frío no se corrieron, porque son la evaluación externa de esta prueba.

## Para Gabriel

- **El PDF.** `entrega/paper.pdf`, copia del `paper/paper_v13.pdf` del artefacto de la corrida. El `.tex` es `entrega/paper.tex`.
- **Los controles.** El cuerpo termina en la página 4 y las referencias en la 5. `lineas_cortas.py --hasta 4 --max 7` no encuentra ninguna. El resumen tiene 168 palabras, debajo del tope provisorio de 170.
- **Qué decide él.** Las seis preguntas de `docs/PREGUNTAS.md`. La que más pesa es la 4, si se pueden volver a correr Silero VAD y AST sin las transformaciones del pipeline. La 1, si el reanálisis es nuevo frente a lo publicado, decide si el artículo se puede enviar.
