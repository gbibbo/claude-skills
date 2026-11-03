# Revisión del v6

Leído entero el 3 de noviembre de 2026, de corrido, en las imágenes de página del PDF (corrida 41682707069), como lo leería un revisor exigente de ICASSP y como lo va a leer Gabriel. Lo que esa lectura encontró se corrigió en la corrida 41683217106, de la que se releyeron las páginas 1 y 4. La relectura de esa versión encontró que RQ3 usaba el nombre de la segunda parte como acción («after threshold calibration»), y el PDF entregado sale de la corrida 41683814552, con esa pregunta corregida («once the threshold is well placed»). Lo escribió y lo leyó la misma sesión. El jurado y los lectores en frío no se corrieron, por indicación del pedido.

Es la única versión que se entrega. Corrige el comentario de Gabriel sobre el v5 y los dos defectos que la revisión del v5 había dejado dichos.

## Veredicto

Se entiende y se sigue como una línea, y el resumen y la introducción ya no abren igual. El resumen sitúa desde los detectores y su dificultad en una casa. La introducción abre desde los sistemas donde importa, con sus citas, y llega a los detectores en su propio orden. La introducción es más liviana que en el v5, porque las huellas de cada causa en las métricas pasaron al método, y cada pregunta es una. Nada de lo que el texto afirma va más allá de lo medido. La recuperación por el umbral validado se afirma solo donde su intervalo no incluye el cero.

## Lo que funciona

- Las aperturas cumplen el punto 6. Ninguna oración de la introducción repite una del resumen, y la conclusión dice qué remedio necesita cada detector en lugar de repetir los hallazgos del resumen.
- El porqué del F1 casi trivial está escrito en la oración (recall uno, precisión igual a la proporción de positivos), sin depender de la cita.
- La introducción deriva las tres causas de los tres elementos de los que depende que una decisión sea un error, y dice por qué la anotación permite aislar cada una. El método abre por lo que cada pregunta necesita medir.
- La tabla agrupa sus columnas por pregunta y su título dice la conclusión. La figura muestra la TV entre la voz en vivo y el fondo en los ocho detectores.
- El resumen tiene 170 palabras.

## Lo que no, y por qué

- **La idea de que algunos sistemas deben ignorar la voz de la TV aparece en la segunda oración del resumen y en la primera de la introducción.** Son oraciones distintas y desde ángulos distintos. El resumen la dice como dificultad general y la introducción como requisito de sistemas concretos, con sus citas. Un lector que lee las dos seguidas puede todavía notar el eco, aunque mucho menos que en el v5.
- **Algunos párrafos de resultados encadenan muchas cifras.** El segundo de 4.1 trae 42 %, 400 cuadros de 10 ms, 0,14 %, 43 %, 19 % y 3 %. Todas son del contenido fijo y cada una sostiene una causa.
- **PANNs tiene en la tabla una BA validada (69,5 %) por debajo de la del umbral por defecto (71,1 %)** y el texto no la comenta, porque el contenido no la nombra y no mueve el argumento.

## Para Gabriel

- El PDF está en `entrega/paper.pdf` y su fuente en `entrega/paper.tex`, copia de `paper/paper_v6.tex`. La fuente compila desde `paper/`, donde están `figs/`, `refs.bib` y el kit.
- Qué vio su comentario que las pasadas no vieron, y dónde más estaba el mismo defecto, está en `docs/COMENTARIOS_GB_v5.md`. Qué cambió en el v6 está al final de `docs/LECTURA.md`.
- Queda abierto lo de `docs/PREGUNTAS.md`, si se nombra una aplicación propia que motive el estudio y si el grupo de 525 fragmentos se llama «TV clips», como quedó, o «TV-only clips».
- Quedan los dos marcadores del doble ciego, `\todo{cita del benchmark}` y `\todo{enlace anónimo}`.
