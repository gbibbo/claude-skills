# Comentarios de Gabriel sobre el v5

Recibido el 3 de noviembre de 2026 por el coordinador de la prueba, sobre `entrega/paper.pdf` (v5). Textual.

> «Parece estar bien, pero se repite la primer oración en el abstract y la introducción. Y en realidad no deben ser iguales.»

## Alcance

Un comentario puntual, sobre la primera oración del resumen y la de la introducción. No pide rehacer una sección entera. Lo que sí vuelve al esquema es la regla que trae, porque obliga a buscar el mismo defecto en todo el texto.

## Qué vio Gabriel que las pasadas no vieron, y por qué

Las dos oraciones del v5 eran casi la misma.

- Resumen. «Off-the-shelf voice activity detectors, speech recognisers and audio taggers can detect speech in domestic audio without in-domain training.»
- Introducción. «Off-the-shelf models can detect speech in domestic audio without labelled recordings from the home.»

Lo vi y lo excusé. Mi `REVISION.md` del v5 dice «La primera oración de la introducción casi repite la del resumen. Es la práctica del lugar y la regla de una idea en un lugar permite que el resumen resuma». Hubo tres causas.

1. **Las dos salieron de la misma fila del esquema.** La oración 1 de la historia y la fila «Intro 1» decían lo mismo, y el resumen y la introducción se escribieron a partir de ella. Ninguna fila decía desde qué ángulo abría cada uno.
2. **La pasada de aperturas les daba la misma tarea.** Sus puntos 1 y 3 piden que las dos sitúen la tarea, y comparé cada apertura con las del género por separado, nunca una al lado de la otra.
3. **Usé una excepción como permiso.** «Una idea, un lugar» deja que el resumen resuma, y lo leí como licencia para que la introducción repitiera al resumen. Afirmé además que repetir era «la práctica del lugar» sin haberlo comprobado en `GENERO.md`, que dice que la introducción abre definiendo la tarea o situando el área con una cita, no repitiendo el resumen.

La lección es que un defecto que la lectura propia ya vio no se cierra con la excepción de una regla. Se corrige o se dice como defecto. La skill vigente ya la tiene, en el punto 6 de «Las aperturas y el título» y en «Una idea, un lugar».

## El mismo problema en el resto del artículo

Se puso cada oración del resumen al lado de la introducción y de la conclusión del v5.

| Oración del resumen | Dónde se repetía | Qué se hace en el v6 |
| --- | --- | --- |
| 1, los detectores listos para usar sin entrenamiento en la casa | Primera oración de la intro | La intro abre por el escenario (la sala, la voz de las personas y la de la TV, con la cita del corpus), sigue por los sistemas que deben ignorar la voz de la TV y llega a los detectores en su propio orden |
| 2, la TV produce voz que solo algunas aplicaciones deben ignorar | Intro 1, con otras palabras | El resumen pasa a decir la consecuencia para la evaluación (la clase positiva depende de la aplicación). La intro da los sistemas concretos con sus citas |
| 4, «we reanalyse their clip-level decisions» | Intro 5, «We reanalyse the clip-level decisions that the benchmark stored» | La intro dice qué permite tener las decisiones guardadas y qué agrega este trabajo, sin repetir la oración |
| 6, el umbral por defecto y su recuperación | Respuesta de la conclusión a RQ2, casi palabra por palabra | La conclusión dice qué remedio necesita cada detector, no lo que se observó |
| 7, las falsas alarmas en la TV que ningún detector separa | Respuesta de la conclusión a RQ3, casi palabra por palabra | Ídem |
