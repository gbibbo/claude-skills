# Indicaciones de Gabriel

Las preferencias de Gabriel sobre cómo se escribe. Mandan sobre el catálogo de las guías. Cada una lleva su fecha y su porqué, para que una sesión futura no la afloje y sepa cuándo se puede levantar. Cada indicación nueva se agrega acá en el mismo turno en que Gabriel la da, con sus palabras si las hay, y si cambia cómo se trabaja, también en `SKILL.md`.

## Alcance

Estas reglas valen para la prosa que escribe la skill. No tocan nada de lo que sigue, aunque lo contradiga.

- Citas textuales, de una persona o de un documento.
- Código, comandos, rutas, nombres de archivos y salidas de programas. Los comentarios dentro del código no entran en esta excepción. Son prosa para el lector y van en el idioma del texto (aclarado el 2026-11-12, porque en el piloto del día anterior una versión dejó los comentarios en inglés dentro de un texto en español y los repitió en prosa).
- Términos técnicos o jurídicos establecidos y nombres propios.
- Formatos cuya sintaxis es obligatoria (YAML, BibTeX, una plantilla oficial, los rangos con `--` de un `.tex`).
- El texto de otra persona que Gabriel pide revisar en grado `pulir`, salvo que pida aplicar su estilo.

Por qué. Al acordar el diseño de la skill, el 11 de noviembre de 2026, quedó asentado que una preferencia de estilo no debe modificar citas, código, expresiones técnicas ni formatos de sintaxis obligatoria.

## Las indicaciones

| Fecha | Indicación | Por qué | Vale para |
| --- | --- | --- | --- |
| Anterior al 2026-11-11 | Prosa sobria y directa. Sin frases de relleno. Cada palabra tiene que sobrevivir a la prueba de borrarla | Regla de escritura del proyecto ERC-LM (`CLAUDE.md`), que Gabriel usa en todos sus documentos | Los dos idiomas (confirmado por Gabriel el 2026-11-12) |
| Anterior al 2026-11-11 | Sin guiones largos, sin punto y coma y sin dos puntos en prosa expositiva. Tampoco el guion corto como puntuación ni en rangos. Se escribe «de 20 a 40 ms» | Misma regla del proyecto. Los dos puntos sí van donde la sintaxis los pide (una hora, una clave de un formato) | Los dos idiomas (confirmado por Gabriel el 2026-11-12). En inglés, «from 20 to 40 ms» |
| 2026-11-12 | Un error de contenido del original se corrige y se avisa en la entrega. En un texto que obliga (una ley, un contrato, una resolución) no se corrige. Se avisa, con la lectura que parece correcta | Respuesta de Gabriel a una pregunta del piloto del 11 de noviembre, en que un agente corrigió avisando y la skill no decía si podía | Los dos idiomas |
| Anterior al 2026-11-11 | En mails, PR y textos para terceros se escribe la versión final y no el diario de cómo se llegó. Va solo el contenido. Los saludos y las formalidades los pone Gabriel | Misma regla del proyecto | Los dos idiomas, en lo que envía Gabriel. Un texto completo que firma otra persona lleva el saludo y el cierre de su género (alcance aclarado el 2026-11-12, porque en el piloto dos agentes no supieron si un correo de una empresa a su clienta los llevaba) |
| Anterior al 2026-11-11 | Un texto para terceros se entrega listo para pegar, sin huecos como `<LINK>`. Si falta un dato, se pide antes de escribir | Misma regla del proyecto | Los dos idiomas |
| 2026-11-03 | Se entrega una sola versión, la definitiva. Las variantes son pruebas internas y no opciones para que Gabriel elija | «no quiero tener que elegir, ya que quiero que el resultado sea único, correcto y definitivo para entregar» (registro de `redactar-articulo`) | Los dos idiomas |
| 2026-10-28 | Quien entrega lee antes el texto entero, con espíritu crítico. Un contador o el informe de otro agente no reemplazan esa lectura | «¿Lees tú las distintas versiones? Quiero que tú mismo tengas espíritu crítico» (registro de `redactar-articulo`) | Los dos idiomas |
| 2026-10-26 | Si el lector tiene que volver atrás para recordar un concepto, el texto no fue claro. Cada concepto con su porqué y cada afirmación sostenida donde aparece | Lectura incremental del artículo de ERC-LM (registro de `redactar-articulo`) | Los dos idiomas. Se cumple sin repetir lo que el lector acaba de leer, con un nombre corto que ya tiene (nota del 2026-11-12, porque en el piloto una versión escribió tres veces el mismo propósito para no remitir atrás) |
| 2026-11-11 | Cuando Gabriel dicta un texto, se escribe como lo dio. Como mucho una línea de reparo, nunca una sustitución | Preferencia asentada antes de crear esta skill | Los dos idiomas |
| 2026-11-17 | Cuando el lector pregunta por una parte de un texto (también de una ley o un contrato), el texto contesta esa parte con todas sus condiciones y excepciones y nombra en una línea lo que el original trata además y no se explica | Decisión de Gabriel sobre la causa 1 del piloto del 12 de noviembre, en que la versión que explicó entero el artículo 30 de la Ley 39/2015 perdió con los dos jueces | Los dos idiomas |
| 2026-11-16 | Un mensaje que le pide algo a otra persona mira primero la relación con ella. Si Gabriel no está en posición de exigir (un cliente, alguien de otro equipo), el pedido va como recordatorio de lo que esa persona ofreció, enganchado a lo último que dijo, sin plazo impuesto. Si son varias cosas, la más importante va primero y aparte, y el resto se agrupa como secundario | «lo noto como que le estás pidiendo algo al cliente! Y no estoy en una posición de exigirles nada! Sino más bien de recordarles para que no se olviden», y «no todo tiene el mismo nivel de importancia», sobre un mensaje de Discord a Jam Lab que listaba cuatro pedidos parejos con un plazo | Los dos idiomas |
| 2026-11-16 | En un mensaje a quien ya tiene el contexto, no va nada que ese lector ya sepa (el porqué que ya escuchó, lo que acordaron en la reunión), y lo que agrega quien escribe por su cuenta (una oferta, un «mientras tanto», una aclaración entre paréntesis) pasa la prueba de borrarlo como cualquier otra frase. «Lo que se agrega» es para lo que al lector le falta, no para lo que suena amable o completo | «elimina todo lo que no agregue nada! ... lo has agregado tú y es totalmente innecesario. Ten en cuenta que cuanto menos texto innecesario, más efectivo el mensaje», sobre el mismo mensaje, que bajó de 164 a 72 palabras sin perder ningún pedido | Los dos idiomas |
| 2026-11-17 | Lo que más pesa es cómo empieza el texto. Si el texto le pide algo al lector, empieza por lo que se le pide y cuántas cosas son, para que sepa que resolviéndolas termina. El texto se presenta como la solución y no como el problema, y el contexto y el porqué van después. Si explica qué es algo, empieza por una definición exacta, y una cifra va después de lo que la explica | «yo valoro mucho cómo empieza el mensaje en realidad», y «en la A se presenta un problema que parece dificil de solucionar (una caldera que se rompió 3 veces), mientras que el correo B es una solución (contestame estos 2 puntos)», sobre su lectura a ciegas del piloto 3, en la que eligió la versión sin skill en el correo de la bomba de agua y en `git bisect` | Los dos idiomas |

## Pendiente de confirmar con Gabriel

Nada por ahora.

- «Si la regla de puntuación (sin guion largo, sin punto y coma, sin dos puntos) rige también cuando escribe en inglés. Hasta que conteste, en inglés se evita el guion largo y el punto y coma donde una oración aparte dice lo mismo, y los dos puntos se usan con normalidad.»
  [RESUELTO 2026-11-12 por respuesta de Gabriel. La regla rige igual en inglés. Los rangos con `--` de un `.tex` siguen afuera, por el alcance de este archivo.]
