# Revisión del v7, título, resumen e introducción

Leído entero el 29 de octubre de 2026, de corrido, como lo leería un revisor exigente de ICASSP. Lo escribió y lo leyó la misma sesión, el escritor A de la prueba v7. **No hay PDF.** Por el alcance de la prueba no se compiló, y la lectura se hizo sobre el texto que `jurado.py extraer` saca de `paper/paper_v7.tex`. El jurado ciego no se corrió, lo corre la sesión que coordina.

## Veredicto

El resumen y la introducción se siguen como una línea. El problema llega antes que lo que se hizo, las tres causas se derivan de una observación antes de medirse, y cada término nuevo aparece con su porqué y antes de usarse. Suena a un colega que sabe de evaluación de detectores. No suena todavía al nivel del v7 de ERC-LM, porque la apertura del resumen es correcta pero delgada, el final del resumen está apretado y la introducción es larga para un artículo de cuatro páginas.

## Lo que funciona

- **La forma del género.** La primera oración del resumen sitúa el problema con el término de la tarea y sin cifras, «we» entra en la cuarta oración después del resultado publicado y de lo que ese resultado mezcla, y el resumen cierra con lo que implica el hallazgo. La introducción cita desde la primera oración. `rasgos` no encuentra ningún rasgo fuera de lo publicado (tabla en `docs/GENERO.md`).
- **El giro de la introducción.** «This alone does not show that they fail to detect speech» separa la cifra publicada de su lectura obvia, y la cuenta de la prevalencia y de Lipton la sostiene en el mismo párrafo, como conocida y no como hallazgo. Es la forma de «Learnable Frontends that do not Learn», el vecino más cercano del corpus, con palabras propias.
- **Las causas antes que las medidas.** El párrafo de las tres causas dice qué remedio pide cada una antes de que aparezca CHiME-Home, así que cuando el lector llega a los grupos ya sabe para qué sirven. La tercera causa se presenta como de la evaluación («TV speech that the target definition labels negative») y no como una etapa del detector.
- **Las huellas.** Cada causa tiene la medida que la aísla y por qué la aísla («The two target definitions disagree only on the TV clips, so the AUROC between live-speech and background clips is invariant to the definition»). Eso hace contestables las preguntas.
- **Las preguntas.** Cada una dice qué se mide, contra qué, y qué querría decir cada respuesta. La RQ3 depende de la RQ2 y lo dice («at the oracle threshold»).
- **La honestidad.** El análisis se declara exploratorio con su razón, el umbral validado tiene su porqué y el bootstrap también.
- **Las cifras.** Las tres del resumen y las cinco de la introducción se compararon con `tools/salida/informe_partes.txt` e `informe_analisis.txt`. Cada una lleva su referente (el azar, el umbral por defecto, el clasificador que dice voz siempre).

## Lo que no, y por qué

1. **La primera oración del resumen es delgada.** «Whether a speech detector in a home should respond to television (TV) speech depends on its application» es verdad al pie de la letra y tiene la forma del género, pero solo presenta la tercera causa. Un revisor que lee las dos primeras oraciones puede esperar un artículo sobre rechazar la voz de la TV, y la pregunta del artículo, por qué una cifra casi trivial no dice qué falla, aparece recién en la tercera. La causa es que el contexto que hace falta para entender «with TV speech labelled either way» es justamente la ambigüedad de la TV. Se probaron otras dos aperturas (`LECTURA_v7.md`, pasada 5) y las dos eran peores. Una que nombre la evaluación sin ser falsa para las casas sin TV no apareció.
2. **«clearly exceeds» es un adverbio donde hay una cifra.** La introducción da el 0,055. En el resumen se dejó la palabra para no sumar una cuarta cifra. Un revisor puede marcarlo como vago.
3. **El final del resumen está apretado.** La séptima oración tiene 30 palabras con el umbral oráculo, el grupo de TV y un AUROC, y la octava usa dos compuestos («near-baseline F1», «speech-source information») que salieron de recortar. Se entienden, pero cuestan. El resumen tiene 173 palabras, tres por encima del tope provisorio, y su altura real en la plantilla no se midió.
4. **El resumen no dice que parte de la pérdida en el umbral por defecto la produce el pipeline del benchmark.** «Thresholds chosen on held-out sessions raise the balanced accuracy of two taggers by up to 19 points» es verdad para el pipeline evaluado. Pero uno de los dos es AST, cuya pérdida sale de la softmax que el pipeline aplica a 527 logits entrenados con sigmoides. Un revisor que después lea el método puede sentir que el resumen presentó como propiedad del detector un efecto del montaje, que es el defecto de registro que la skill más teme. El otro, E-PANNs, no sufre ninguna transformación, así que la cifra máxima (19,2) no depende del pipeline. Agregar «as run in the benchmark pipeline» cuesta seis palabras que el resumen no tiene. Es una decisión de Gabriel (PREGUNTAS 4).
5. **«Other applications need not reject it» no tiene ejemplo.** La definición con la TV positiva queda motivada solo por negación. El contenido prohíbe inventar la aplicación (PREGUNTAS 2), así que la oración queda así hasta que Gabriel la dé.
6. **La introducción es larga para cuatro páginas.** Tiene 711 palabras, más o menos una columna y algo, y deja menos de tres páginas para el trabajo relacionado, el método, los resultados con su tabla y su figura y la conclusión. Cuando el cuerpo exista, lo primero que puede pasar al método es la oración de por qué BA y no F1 y el detalle del bootstrap. El párrafo de las huellas, con 172 palabras y tres medidas, es el más pesado de leer.
7. **La introducción no decía qué es nuevo frente al benchmark, y se arregló en esta lectura.** Se infería de «were defined after the benchmark's results were known», pero no se afirmaba. En doble ciego el artículo se lee como el reanálisis del benchmark de otros, y un revisor iba a preguntar qué agrega además de releer decisiones guardadas. Ahora el último párrafo dice «The benchmark reported only aggregate figures. The groups, the threshold choice and the intervals below are ours…», con once palabras más. Lo que queda abierto es si eso alcanza como aporte, que es contenido y no prosa.
8. **Los ocho detectores no se nombran en la introducción.** La lista salió al método por largo. La RQ2 habla de «the detectors that output a continuous score», que el lector no puede identificar hasta el método. No lo pierde, pero tampoco sabe cuáles son.
9. **No hubo lectura en PDF.** Los cortes de columna, la posición de los encabezados de las preguntas y el alto real del resumen no se controlaron.

## Para Gabriel

- **Dónde está.** `paper/paper_v7.tex`, sin compilar. El texto que ven los jueces está en `jurado/v7.json`. El género, el esquema y la lectura están en `docs/GENERO.md`, `docs/ESQUEMA_v7.md` y `docs/LECTURA_v7.md`.
- **Qué se leyó y cómo.** Seis pasadas de la skill y una lectura final de corrido, todas sobre el texto plano y de a un párrafo, con los cambios anotados en `LECTURA_v7.md`.
- **Qué dijo `rasgos`.** Ningún rasgo fuera del 5 al 95 % de los 24 publicados. Cerca del borde quedan la fracción de oraciones con cifra (0,38 contra 0,55) y la oración donde entra «we» (la cuarta, contra 4,85).
- **Qué decide.**
  - Si el resumen dice que la pérdida de AST en el umbral por defecto la produce el pipeline (punto 4).
  - Qué aplicación cuenta la voz de la TV como positiva, para darle un ejemplo a la definición inclusiva (punto 5).
  - Qué pasa al método cuando exista el cuerpo, si la introducción no entra (punto 6). La propuesta es la oración de BA contra F1 y el detalle del bootstrap.
