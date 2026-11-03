# Revisión del v5

Leído entero el 3 de noviembre de 2026, de corrido, en las imágenes de página del PDF del v4 (corrida 41669595816), como lo leería un revisor exigente de ICASSP y como lo va a leer Gabriel, sin una lista en la mano. Lo escribió y lo leyó la misma sesión. Los dos defectos que encontró esa lectura se corrigieron en el v5 (corrida 41670270057), y de ese PDF se releyeron las páginas 3 y 4, donde estaban los cambios y donde termina el cuerpo. El jurado de la sección 4 y los lectores en frío no se corrieron, por indicación del pedido, así que este veredicto no tiene un ancla fuera de quien escribió.

## Veredicto

Se entiende y se sigue como una línea. El resumen va de la tarea a la dificultad, al benchmark, a lo que se hizo, a un hallazgo por causa y a lo que implica. La introducción deriva las tres causas de los tres elementos de los que depende que una decisión sea un error, antes de nombrarlas, y la anotación de CHiME-Home vuelve contestable cada pregunta. Los resultados cuentan qué se vio, de dónde sale y qué contesta, sin volver a explicar las huellas que dio la introducción. Suena a un colega del área, con los términos del área (discriminability, threshold-independent, all-positive baseline, cluster bootstrap). Lo que más lo debilita es la densidad de cifras en algunos párrafos y un resumen algo largo.

## Lo que funciona

- Las aperturas tienen la forma del género. La primera oración del resumen nombra la tarea y el escenario sin cifras, la segunda dice la dificultad en general, y el benchmark entra recién en la tercera. La introducción empieza por la tarea y sus detectores, con citas, antes de lo técnico.
- El porqué del F1 casi trivial está escrito en la oración, sin depender de Lipton. El clasificador que dice voz siempre tiene recall uno y precisión igual a la proporción de positivos, y uno sin información no gana precisión etiquetando menos.
- Cada parte tiene su huella dicha una sola vez, en la introducción, y su medida en el método. Las respuestas al final de cada subsección dicen qué muestra el resultado sobre el mecanismo y no repiten las cifras del párrafo.
- La tabla agrupa sus columnas por pregunta y su título dice la conclusión. La figura muestra el giro del argumento, la TV entre la voz en vivo y el fondo en los ocho detectores.
- Los controles de la conclusión le dicen al experto algo que no es de manual. El primero dice por qué el AUROC solo informa en los fragmentos cuya etiqueta no depende de la definición.

## Lo que no, y por qué

- **El resumen tiene 177 palabras** contra un tope provisorio de unas 170. Cada oración quedó con una idea, y bajar más obliga a sacar la definición de «live speech» o la del grupo de TV (`PREGUNTAS.md`, 1).
- **«whatever the label of TV audio»**, en la tercera oración del resumen, es correcto pero se lee con esfuerzo. La versión explícita («whether or not TV audio was labelled as speech») costaba tres palabras que el tope no daba.
- **La primera oración de la introducción casi repite la del resumen.** Es la práctica del lugar y la regla de una idea en un lugar permite que el resumen resuma, pero un lector atento lo nota.
- **Algunos párrafos de resultados encadenan muchas cifras.** El segundo de 4.1 trae 42 %, 400 cuadros de 10 ms, 0,14 %, 43 %, 19 % y 3 %. Todas están en el contenido fijo y cada una sostiene una causa, así que no se sacaron, pero un revisor apurado puede perder ahí qué afirma el párrafo.
- **PANNs tiene en la tabla una BA validada (69,5 %) por debajo de la del umbral por defecto (71,1 %)** y el texto no la comenta, porque el contenido no la nombra y no mueve el argumento. Un revisor puede preguntarlo.
- **El título es una pregunta.** Es corto (11 palabras) y dice el objeto y el escenario, pero no lo que se encontró.

## Para Gabriel

- El PDF está en `entrega/paper.pdf` y su fuente en `entrega/paper.tex`, copia de `paper/paper_v5.tex`. La fuente compila desde `paper/`, donde están `figs/`, `refs.bib` y el kit.
- Qué cambió en cada vuelta está en `docs/LECTURA.md`, y el esquema completo en `docs/ESQUEMA.md`.
- Lo que decide él está en `docs/PREGUNTAS.md`. Si el resumen puede quedar en unas 177 palabras, si se nombra una aplicación propia que motive el estudio y si el grupo de 525 fragmentos se llama «TV clips», como quedó, o «TV-only clips», como decía la figura que venía.
- Quedan los dos marcadores del doble ciego, `\todo{cita del benchmark}` y `\todo{enlace anónimo}`.
