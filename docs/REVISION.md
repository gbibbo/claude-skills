# Revisión del v5

Leído entero el 3 de noviembre de 2026, de corrido, en las imágenes de página del PDF de la corrida 41670381696, como lo leería un revisor exigente de ICASSP y como lo va a leer Gabriel. Lo escribió y lo leyó la misma sesión, un escritor sin contexto previo con la skill `redactar-articulo`. Por pedido de la tarea no se corrieron el jurado de la sección 4 ni lectores en frío, así que esta lectura es la única vara del texto, y es del mismo modelo que lo escribió.

## Veredicto

Se entiende y se sigue como una línea. Primero la tarea y la casa con TV, después por qué una cifra casi trivial no dice qué falla, después las tres causas, cómo la anotación permite separarlas, una pregunta por causa y una subsección de resultados por pregunta. El registro es el de un colega, con los términos del área (discriminability, threshold calibration, oracle y cross-validated threshold, all-positive baseline), sin explicar lo que el lector sabe y sin etiquetas de fuerza. El cuerpo entra justo en cuatro páginas, sin una línea de margen.

## Lo que funciona

- El resumen abre con la tarea y su dificultad. El benchmark recién aparece en la tercera oración y «we» en la cuarta. Da una cifra por hallazgo, cada una con su referente (AUROC de 0,93 contra el azar, 19 puntos contra el umbral validado, 0,71 contra el L/B).
- Las tres causas se derivan en la intro antes de nombrarse («Whether a clip-level decision is an error depends on three elements…»). Cada una trae su remedio, y la intro dice que la tercera es de la evaluación y no del detector.
- Los grupos de CHiME-Home dan la huella de cada causa en un párrafo, y las preguntas dicen qué querría decir cada respuesta.
- Cada subsección de resultados abre con lo que se vería si la explicación rival fuera cierta, da el dato, cierra con «So, for RQx» y deja la bisagra hacia la siguiente. RQ1 deriva a «threshold or target definition» y RQ2 a la diferencia que nace en los 525 fragmentos de TV.
- Las conjeturas (Whisper, E-PANNs, TV sin voz) van con el verbo que corresponde y con la prueba que las separaría.
- Las rarezas del pipeline de Silero VAD y AST van en el método como lo que se midió, y en resultados como causa del número. No se presentan como un hallazgo sobre los detectores.
- La tabla está ordenada por pregunta (RQ1, RQ2 y RQ3 en el encabezado) y la figura se imprime después del párrafo que la presenta.

## Lo que no, y por qué

- **El título cubre a los etiquetadores y no a los ocho detectores.** El hallazgo que importa es ese, pero para los tres de decisión dura lo que limita sí es la discriminabilidad. Un revisor lo puede leer como recorte. Se eligió un título que afirma lo encontrado, contra el v8 de la prueba, que preguntaba.
- **«Television audio» y no «television speech».** El título y el cierre de RQ3 decían «TV speech» en el v4. Los datos muestran que el audio de la TV sube los puntajes de voz (AUROC TV/B), y que sea la voz de la TV es la conjetura de 4.3. En el v5 se corrigió a lo que los datos sostienen. La intro sigue definiendo la tercera causa como respuesta a la voz de la TV, porque esa es la definición del contenido fijo.
- **El tercer control de la conclusión es una práctica conocida.** «Before adopting a default threshold, select one on other sessions of the same home» es una recomendación del contenido fijo, y `lo_aprendido.md` advierte que elegir el umbral en datos separados no es una lección. Se lo dejó con la razón propia del caso (el reescalado del pipeline y la salida por fragmento corren el rango útil lejos de 0,5), que es lo que el lector no sabía.
- **El párrafo 2 de la intro hace dos cosas.** Presenta las tres familias de detectores y el resultado del benchmark. Se lee sin tropiezo, pero es el más largo del artículo.
- **El resumen tiene 172 palabras según `control_tex.py`.** Está apenas por encima del tope de «unas 170», y la plantilla lo acepta por altura.
- **«lose up to 19 points of balanced accuracy» en el resumen no dice contra qué.** Se entiende por la cláusula siguiente. Nombrar el oráculo pediría definirlo en el resumen.
- **No queda margen de largo.** El cuerpo termina en la última línea de la página 4, y cualquier cambio que agregue una línea empuja la conclusión a la página 5.

## Para Gabriel

- **PDF.** `entrega/paper.pdf`, compilado en la corrida 41670381696 de `gbibbo/claude-skills`. La fuente es `entrega/paper.tex`, igual a `paper/paper_v5.tex`.
- **Qué se leyó y cómo.** Cada versión se leyó entera en las imágenes de página, de a un párrafo. Las anotaciones de las siete pasadas están en `docs/LECTURA.md` y el esquema extendido al cuerpo en `docs/ESQUEMA.md`.
- **Jurado.** No se corrió, por pedido de la tarea.
- **Duda de contenido, no resuelta en la prosa.** En la tabla, PANNs tiene BA 69,5 con el umbral validado entre sesiones y 71,1 con el de 0,5. El contenido fijo no lo comenta, y el texto decía que el umbral validado «recupera» la pérdida de los etiquetadores. Ahora el texto dice que en PANNs y PaSST, que pierden poco en 0,5, no da una ganancia confiable. Lo sostienen los intervalos de `tools/salida/informe_partes.txt` (gan_loso_cmf de PANNs −0,016 [−0,050, 0,023] y de PaSST 0,028 [−0,007, 0,063]), pero no figura en `CONTENIDO.md`. Gabriel decide si queda.
- **Figura.** Se regeneró con los términos del glosario («TV clips», «positive rate», «oracle threshold») y 1,75 pulgadas de alto, en `paper/figs/grupos_v4.pdf`. Los datos no cambiaron.
- **Lo que queda marcado.** `\todo{cita del benchmark}` y `\todo{enlace anónimo}`, como pide el doble ciego.
