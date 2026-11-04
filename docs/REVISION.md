# Revisión de la versión entregada (v15)

Leído entero el 4 de noviembre de 2026 en el PDF del v15, como lo leería un revisor exigente de ICASSP y como lo va a leer Gabriel. Lo escribió y lo leyó la misma sesión, un escritor sin contexto previo que siguió `redactar-articulo/SKILL.md`. El v15 responde a la evaluación externa del v14 (`docs/EVALUACION_v14.md`). Los síntomas, sus causas, las decisiones y el cotejo del resumen, el epígrafe, las preguntas y la conclusión con el cuerpo están en `docs/LECTURA.md`, «Vuelta 2 de la evaluación externa».

## Veredicto

Se entiende y se sigue como una línea, y el resumen ya no afirma más que el cuerpo. La vuelta 2 mostró que, al apretar el resumen, se habían caído las premisas que limitan tres afirmaciones (el AUROC de un punto de los detectores de solo decisiones, el reescalado de AST, que L/TV está por encima del azar). El v15 las devuelve al resumen y a la conclusión y cambia «no threshold separates» por «only weakly» en todos los lugares. Para hacerles lugar, el resumen dejó la tasa de 3 % en el fondo y el contraste con mejor discriminación, que siguen en la conclusión y en el cuerpo. Lo más débil sigue siendo la densidad de cifras en los resultados, que viene del contenido fijo, y que dos detectores se miden con el reescalado del propio benchmark.

## Lo que funciona

- **El resumen dice lo medido con sus límites.** Los etiquetadores discriminan la voz en vivo de los sonidos de la casa (AUROC de 0,93 o más). Los VAD y los Whisper tienen demasiado pocos puntos de operación para juzgar su discriminación. A dos etiquetadores, uno con puntajes reescalados por el benchmark, el umbral por defecto les cuesta unos 18 puntos frente al mejor umbral, y otras sesiones los recuperan. En el mejor umbral clasifican como voz la mitad de los fragmentos con TV y los separan solo débilmente de los de voz en vivo.
- **El resumen, el epígrafe, las preguntas y la conclusión dicen lo mismo con la misma fuerza.** «only weakly» en los cuatro, el reescalado en el resumen, en la respuesta a RQ2 y en la conclusión, y la nota † dice entre qué grupos el AUROC es igual a la BA.
- **Los controles, aplicados fila por fila, llevan a la conclusión del artículo**, y el segundo ya no discute un control que el artículo no propone.
- **Las aperturas y las tres partes** siguen como en el v13 y el v14. El jurado las puso primeras o segundas en las dos vueltas.

## Lo que no, y por qué

1. **Los resultados 4.1 y 4.2 siguen densos.** El contenido es fijo y sin apéndice, así que las ramas laterales se quedan en el cuerpo, en pocas oraciones y con su fuerza de conjetura.
2. **El resumen no da una respuesta al título para los VAD y los Whisper.** Dice que su discriminación no se puede juzgar con tan pocos puntos, que es lo que la medida permite. Que sus decisiones separan mal la voz en vivo de los sonidos de la casa está en la conclusión. Un lector puede echar en falta la respuesta para ellos en el resumen.
3. **Silero VAD y AST se miden con el reescalado del benchmark.** El texto lo dice en el método, en cada resultado afectado, en el resumen y en la conclusión. Es la pregunta 4 de `docs/PREGUNTAS.md`.
4. **La página 4 queda llena.** Cualquier oración que se sume obliga a sacar otra.
5. **Las marcas rojas del benchmark y del código** siguen, por el doble ciego.

## Para Gabriel

- **El PDF.** `entrega/paper.pdf`, copia del `paper/paper_v15.pdf` del artefacto de la corrida. El `.tex` es `entrega/paper.tex`.
- **Los controles.** El cuerpo termina en la página 4 y las referencias en la 5. `lineas_cortas.py --hasta 4 --max 7` no encuentra ninguna. El resumen tiene 168 palabras.
- **Qué decide él.** Las seis preguntas de `docs/PREGUNTAS.md`. La que más pesa es la 4, si se pueden volver a correr Silero VAD y AST sin el reescalado. La 1, si el reanálisis es nuevo frente a lo publicado, decide si el artículo se puede enviar.

## Las versiones anteriores, resumidas

- **v13.** Se leyó entero y se corrigieron tres defectos chicos. La evaluación externa encontró que el resumen y la conclusión decían la interpretación en lugar de la medida (voz de la TV, «not a better detector», la parte de las falsas alarmas) y que el segundo control contradecía el argumento al aplicarlo a la tabla.
- **v14.** Corrigió eso en todo el artículo. La evaluación externa encontró que el resumen, al apretarse, había perdido las premisas que limitan tres afirmaciones.
