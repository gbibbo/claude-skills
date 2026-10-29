# Comentario de Gabriel sobre el v5 y revisión del v6

## El comentario

El 28 de octubre de 2026 Gabriel preguntó «¿Qué opinás de este comienzo? "In domestic audio, part of the speech may be reproduced by a television (TV), and some applications must reject that part."». Cuando le propuse cómo corregirlo, contestó «No sé, corregilo como creas adecuado. Pero corregilo».

**Qué vio que las pasadas no vieron.** La primera oración del resumen era una verdad obvia. No le decía nada a un experto, no decía de qué trataba el artículo y podía abrir cualquier artículo sobre audio doméstico. El «may» la volvía cierta y a la vez mostraba que no tenía nada firme que afirmar. Era casi la misma oración que la lectura literal ya había señalado en el v2. Pasó todas las pasadas del v5 y también mi lectura, porque se leía suave, y nadie la miró sola.

## Qué cambió en el v6

El v6 lo escribí yo, la sesión que coordina la prueba, siguiendo la skill. No lo escribió una sesión nueva. Es igual al v5 salvo el resumen y los dos primeros párrafos de la introducción.

- **El resumen** abre con la observación que plantea el problema, «On a public benchmark of domestic recordings, none of eight off-the-shelf speech detectors exceeds the F1 of the all-positive baseline by more than 0.055, whether or not television (TV) speech is labelled as speech». Que algunas aplicaciones deben ignorar la voz de la televisión pasa a la segunda oración, como razón de por qué importa. Dos oraciones que comparaban «live speech» con «clips» dicen ahora «clips with live speech». Tiene 175 palabras, contra 201 del v5.
- **La introducción** abre con la misma observación, contada desde el benchmark, y no con las familias de detectores.
- **El segundo párrafo** dejó de enumerar «The first concerns… The second… The third…» y razona cada fuente de error con su condición y su remedio.

## Lectura de quien entrega

Leí la primera página del PDF de la corrida 40794778595 de corrido, y la primera oración del resumen y la de la introducción solas, con las tres preguntas que ahora tiene la skill.
- **¿Podría abrir otro artículo?** No.
- **¿Qué aprende de ella un experto?** Que ocho detectores apenas superan al clasificador trivial con las dos definiciones del objetivo.
- **¿Dice de qué trata el artículo?** Sí. Se trata de detectores de voz evaluados en audio doméstico, de su F1 y de cómo se etiqueta la televisión.

El resto del artículo es el del v5, que leí entero en la ronda anterior. El cuerpo sigue entrando en cuatro páginas.

**Lo que queda.**
- La rama lateral de 4.1 sobre los modos de falla de los detectores que solo dan decisiones.
- El párrafo de RQ2 del trabajo relacionado, que junta tres temas.
- Los `\todo` de la cita del benchmark y del enlace anónimo, que dependen de PREGUNTAS 1 y 5.
