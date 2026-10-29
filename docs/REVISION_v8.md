# Revisión del v8, título y aperturas

Escrita el 29 de octubre de 2026 por la misma sesión que escribió el v7 y el v8 (escritor A), siguiendo la sección 6 de la skill con los comentarios de `docs/COMENTARIOS_GB_v7.md`. **No hay PDF.** Por el alcance de la prueba la lectura se hizo sobre el texto que `jurado.py extraer` saca de `paper/paper_v8.tex`. El jurado no lo corrí.

## Lo que vio Gabriel y las pasadas no vieron

**1. La primera oración del resumen no se entendía entera.** «Whether a speech detector in a home should respond to television (TV) speech depends on its application» abre con una pregunta indirecta como sujeto, y el lector tiene que sostener «whether…» hasta llegar al verbo. Además plantea una subcuestión (si el detector debe responder a la TV) antes de decir qué es la tarea y dónde importa.
- **Por qué no lo vi.** La juzgué por si era verdad al pie de la letra y por si cumplía la función del género. Lo era y la cumplía. No la juzgué por si la entiende entera, en una lectura, alguien que no sabe de qué trata el artículo. El modelo que lee sabe el artículo entero, y ninguna pasada simulaba a un lector sin contexto. En la revisión del v7 la marqué como «delgada», pero comparándola solo con alternativas de la misma familia, todas centradas en la TV.
- **La causa de fondo.** Armé el resumen hacia atrás desde el contenido. La oración del benchmark decía «with TV speech labelled either way», y para que eso se entendiera la primera tenía que plantear la ambigüedad de la TV. El orden salió del argumento y no de lo que el lector necesita primero, que es el área.

**2. La segunda oración iba al benchmark.** Gabriel pidió que siguiera contextualizando y no entrara en un estudio que no es este.
- **Por qué no lo vi.** En `docs/GENERO.md` anoté que la segunda oración trae la limitación, y tomé el resultado del benchmark como esa limitación. Además usé como modelo «Learnable Frontends that do not Learn», que parte de un hallazgo ajeno, pero ese movimiento está en su introducción, y yo lo trasplanté al resumen. `rasgos` solo mide las cifras de la primera oración y dónde entra «we», así que no podía verlo.

**3. La introducción empezaba de lleno.** La primera oración afirmaba algo técnico sobre los detectores.
- **Por qué no lo vi.** El género define la tarea en la primera oración, y la regla de registro de la skill dice que a un lector de ICASSP no se le explica qué es un VAD. Resolví el choque saltando la definición. Después la pasada del largo unió los dos primeros párrafos y sacó frases de contexto para que la RQ3 entrara antes del corte de 750 palabras. La presión del largo y la regla de registro empujaron afuera justo el comienzo suave.

**4. El título tenía 18 palabras.** Seguí la regla de nombrar las tres partes en el título.

**La lección.** Las aperturas se juzgan por lo que entiende de ellas, en una lectura, alguien que no conoce el trabajo, y no por si son verdaderas o tienen la forma del género. Eso solo lo mide un lector sin contexto, y por eso la pasada nueva tiene una prueba en frío. Ya está en `referencias/indicaciones_gabriel.md` (filas del 29 de octubre) y en la pasada «Las aperturas y el título» de `SKILL.md`, así que no toqué la skill.

**El mismo problema en el resto del texto.** El resto de la introducción ya abría cada párrafo con su afirmación. El riesgo está en las secciones que esta prueba no escribe (trabajo relacionado, método y resultados), donde cada una tendría que situar antes del detalle.

## Qué cambió del v7 al v8

- **El título.** «Discriminability, Threshold Calibration and Target Definition as Causes of Error in Off-the-Shelf Speech Detection at Home» (18 palabras contando por guiones) pasó a «What Limits Off-the-Shelf Speech Detection in Homes with a Television?» (11 por espacios). Pregunta en vez de afirmar «Fail», porque la prueba en frío marcó que un detector que marca la voz de la TV hace su trabajo con una de las dos definiciones.
- **Las dos primeras oraciones del resumen.** «Speech detection is the front end of many speech systems, including voice-controlled devices in homes. A voice-controlled device must ignore television (TV) speech, but other applications may label it as speech.» Nada del benchmark. El benchmark pasó a la tercera, y la oración de lo que mezcla la métrica se unió con la de lo que hacemos para que «we» siga en la cuarta.
- **El primer párrafo de la introducción.** Es nuevo y dice qué es la detección de voz, en qué sistemas es la primera etapa, por qué una casa es difícil y qué exige un dispositivo que responde a órdenes. Los detectores listos para usar pasaron al segundo párrafo, delante del benchmark.
- **Lo demás.** Solo lo necesario para que encaje y para no pasar el corte de 750 palabras (`LECTURA_v8.md`).

## La prueba en frío

Seis subagentes, uno por versión de la apertura, leyeron solo el título y las dos primeras oraciones (`LECTURA_v8.md`). Todos entendieron el tema y por qué importa. Desde la cuarta versión predijeron el artículo, que los errores se separan por causa y que la mayor parte de las falsas alarmas viene de la voz de la TV. Los arreglos sacaron una atribución falsa a la detección de voz, una mezcla de etapas, un camino de jardín, un verbo elidido, un título que exageraba y la idea clave enterrada en una relativa.

## Veredicto

Las aperturas ahora sitúan antes de entrar en el estudio, y un lector sin contexto las entiende en una lectura, que es lo que pidió Gabriel. El título es corto. El resto del resumen y de la introducción no cambió en lo que el v7 tenía de bueno.

## Lo que todavía no funciona

1. **La primera oración del resumen es obvia para un experto.** Los seis lectores lo dijeron. Es la función que tiene en el género y la introducción liviana que pidió Gabriel, pero una versión que dijera algo más preciso sin volver a la subcuestión no apareció.
2. **El título pregunta y no dice lo que se encontró.** Varios lectores preguntaron «limits what». Un título con el hallazgo («Audio Taggers Separate Live Speech at Home but Not Its Source») sería más directo, pero deja afuera el umbral y los detectores que separan mal.
3. **Queda una objeción de encuadre.** Los seis lectores dijeron que rechazar la voz de la TV es otra tarea y que un VAD que la marca hace su trabajo. El artículo lo contesta con la definición del objetivo, pero recién a partir de la cuarta oración del resumen. Un revisor puede leer el título como un error de categoría.
4. **El largo.** El resumen tiene 175 palabras, cinco por encima del tope provisorio. La introducción tiene 738, cerca del corte de 750 del jurado, y es larga para un artículo de cuatro páginas.
5. **Falta una cita general** para la detección de voz como primera etapa (`\todo{cita general}`, PREGUNTAS 7).
6. **Siguen abiertos** el aviso sobre el pipeline en la pérdida de AST (punto 4 de `REVISION_v7.md`) y el ejemplo de una aplicación que cuenta la voz de la TV como positiva.
7. **No hubo lectura en PDF.**
