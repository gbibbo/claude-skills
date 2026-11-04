# Revisión de la versión entregada (v14)

Leído entero el 4 de noviembre de 2026, de corrido, en el PDF del v14, como lo leería un revisor exigente de ICASSP y como lo va a leer Gabriel. Lo escribió y lo leyó la misma sesión, un escritor sin contexto previo que siguió `redactar-articulo/SKILL.md`. El v14 responde a la evaluación externa del v13 (`docs/EVALUACION_v13.md`), cuyos síntomas, causas y decisiones están en `docs/LECTURA.md`, «Vuelta 1 de la evaluación externa». La revisión del v13 queda resumida al final.

## Veredicto

Se entiende y se sigue como una línea, y ahora el resumen y la conclusión dicen lo que el registro sostiene con la misma fuerza. La evaluación del v13 mostró que el resumen y la conclusión hablaban de la voz de la TV donde lo medido es el audio de la TV, que su remedio oponía la fuente a «a better detector» y que el segundo control, aplicado a la tabla, contradecía el argumento del artículo. Las tres cosas tenían la misma causa, decir el resultado con su interpretación y no con la medida que lo sostiene. El v14 lo corrige en todo el artículo, no solo donde los lectores lo vieron. Lo más débil sigue siendo la densidad de cifras en los resultados, que viene del contenido fijo, y que dos detectores se miden con transformaciones del pipeline del propio benchmark.

## Lo que funciona

- **El resumen responde el título con lo medido.** Los etiquetadores discriminan la voz en vivo de los sonidos de la casa (AUROC de 0,93 o más), a dos de ellos el umbral por defecto les cuesta unos 18 puntos de BA que otras sesiones recuperan, y en el mejor umbral clasifican como voz la mitad de los fragmentos con TV contra 3 % o menos del fondo. La tasa reemplaza a la parte de las falsas alarmas, que dependía del tamaño de los grupos.
- **La conclusión y el resumen dicen lo mismo.** Nombran los mismos detectores para RQ2, y la última oración de las dos se limita a las falsas alarmas de los etiquetadores y a lo que el artículo puede decir de ellas, que mejor discriminación entre voz y sonidos de la casa no las quitaría.
- **Los controles, aplicados fila por fila, llevan a la conclusión del artículo.** El primero pide el AUROC de los puntajes y no de las decisiones. El segundo juzga el umbral por la brecha hasta el oráculo, que señala a E-PANNs, AST y Silero VAD y no a PANNs ni, con fuerza, a PaSST. El tercero compara tasas, que en los etiquetadores apuntan a la TV y en WebRTC VAD no.
- **El revisor apurado encuentra los términos donde mira.** El epígrafe de la tabla define los grupos, las dos definiciones, los tres umbrales y las marcas, y el título de la figura dice lo que el texto saca de ella.
- **Las aperturas, las tres partes y la fuerza de cada causa** siguen como en el v13 (ver abajo).

## Lo que no, y por qué

1. **Los resultados 4.1 y 4.2 siguen densos.** *Causa.* El contenido es fijo y sin apéndice, así que las ramas laterales (el cálculo por cuadro de WebRTC VAD, las conjeturas sobre Whisper, la de la TV sin voz) se quedan en el cuerpo, en pocas oraciones y con su fuerza de conjetura.
2. **Silero VAD y AST se miden con el pipeline del benchmark, que les cambia la escala.** El texto lo dice en el método, en cada resultado afectado y en la conclusión («through rescaled scores»). Es la pregunta 4 de `docs/PREGUNTAS.md`.
3. **La página 4 queda llena hasta el pie.** Cualquier oración que se sume obliga a sacar otra. Las referencias empiezan en la página 5.
4. **El resumen está en 168 palabras**, con cuatro cifras (0,93, 18, la mitad y 3 %), una más que la mediana del género y dentro del 90 %. Cada una lleva su referente.
5. **Las marcas rojas del benchmark y del código** siguen, como pide la ficha para el doble ciego.

## Lo que se leyó y cómo

Nueve pasadas sobre el PDF compilado hasta el v13, cada una anotada en `docs/LECTURA.md`, y la lectura de entrega. Después, la evaluación externa del v13 (jurado y dos lectores en frío, corridos por la sesión que coordina) y la vuelta que produjo el v14, pensada síntoma por síntoma hasta su causa y cotejada con `docs/AFIRMACIONES.md`, donde quedaron marcadas como refutadas las entradas equivocadas (R1.3, C1, C2, R3.1, R3.5 y la RQ3 anterior). El hueco de la página 3 no aparece en el v14.

## Para Gabriel

- **El PDF.** `entrega/paper.pdf`, copia del `paper/paper_v14.pdf` del artefacto de la corrida. El `.tex` es `entrega/paper.tex`.
- **Los controles.** El cuerpo termina en la página 4 y las referencias en la 5. `lineas_cortas.py --hasta 4 --max 7` no encuentra ninguna. El resumen tiene 168 palabras.
- **Qué decide él.** Las seis preguntas de `docs/PREGUNTAS.md`. La que más pesa es la 4, si se pueden volver a correr Silero VAD y AST sin las transformaciones del pipeline. La 1, si el reanálisis es nuevo frente a lo publicado, decide si el artículo se puede enviar.

## La revisión del v13, resumida

El v13 se leyó entero en el PDF del v11 y se corrigieron tres defectos chicos («although» por «yet», «evaluated» repetido y el cierre del párrafo de RQ3 en el trabajo relacionado). Su veredicto fue que se entendía y se seguía como una línea. No vio lo que la evaluación externa encontró, porque quien escribe lee en el resumen lo que quiso decir, y porque el cotejo de los controles con el propio caso se hizo de memoria y no sobre la tabla.
