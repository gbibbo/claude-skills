# Revisión del v5

Leído entero el 28 de octubre de 2026, de corrido, en el PDF de la corrida [40789646426](https://github.com/gbibbo/claude-skills/actions/runs/40789646426) (`paper/paper_v5.pdf` del artefacto `paper-pdf`), como lo leería un revisor exigente de ICASSP y como lo va a leer Gabriel. Lo escribió y lo leyó la misma sesión, que es el mismo modelo, así que esta lectura no reemplaza la de Gabriel. La pasada 0 sobre el v4, las seis pasadas sobre el v5 y la lectura de control están en `docs/LECTURA_v5.md`.

## Veredicto

El v5 se lee como un análisis de detección escrito por alguien del área. Las partes son conceptos que un lector de ICASSP ya tiene (discrimination, threshold calibration, target definition). Las cifras se leen con las cantidades de la teoría de detección (hit rate, false-alarm rate, prevalence, oracle threshold, all-positive baseline), y los predicados son los del área («conflates», «is threshold-independent», «invariant to the target definition»). La línea del v4 se conservó, porque el orden de los párrafos es el mismo. Mejora claramente el registro del v4. No lo hace más liviano. Sigue siendo denso, y un revisor puede discutir dos decisiones de nombre que dejo abiertas abajo.

## Lo que funciona

- **Los nombres de las partes.** En el v4 eran el objeto medido («threshold», «TV speech»). Ahora son el concepto, y entran en la introducción con su mecanismo y su remedio, antes de las preguntas, así que cada pregunta llega con un concepto que el lector ya tiene.
- **Las cantidades.** «Hit rates of 83 to 90% on live-speech clips with false-alarm rates of at most 3% on background clips» y «Any threshold that yields a high hit rate on live-speech clips therefore also yields a high false-alarm rate on TV-only clips» dicen en el lenguaje de la teoría de detección lo que el v4 decía con «answers "speech" to». La segunda es el argumento central de RQ3 y ahora se reconoce como un compromiso entre aciertos y falsas alarmas.
- **Los umbrales.** «Oracle threshold» y «cross-validated threshold (leave-one-session-out)» reemplazan a «best» y «transferred», y el primero ya dice que es inalcanzable en uso.
- **La línea de base.** «All-positive baseline» reemplaza a «answering "speech" to every clip», que aparecía siete veces.
- **Lo que arregló la lectura literal.** La conclusión del v4 atribuía al umbral por defecto el F1 del benchmark, medido en otro umbral. El v5 lo corrige diciendo que las puntuaciones de los etiquetadores tienen la información y que sus errores vienen de la TV y del umbral por defecto.
- **Las cifras y las citas** son las del v4. Lo comprobé con una comparación automática de los `.tex`. El único número que cambia es el ancho de la figura (0,86 a 0,82 del ancho de columna).

## Lo que no, y por qué

- **El resumen tiene 201 palabras,** contra el tope provisorio de 170 y las 186 del v4. Las pasadas 3 y 4 sumaron exactitud y la 6 lo bajó de 216. Cada recorte más que probé sacaba un referente, una causa o el control final. Con la plantilla oficial el límite es de altura, y hay que medirlo ahí.
- **El título ya no nombra la TV.** «Error Sources of Off-the-Shelf Speech Detectors in Domestic Audio» nombra la pregunta en el lenguaje del área y entra en una línea. La TV, que es lo propio de este trabajo, aparece recién en la primera oración del resumen. Con dos líneas de título el cuerpo no entraba.
- **«Target definition» como tercera parte** es un concepto de la evaluación y no del detector. El texto lo dice así («every error that depends on the target definition»), pero un revisor puede preguntar si es una fuente de error del detector. El v1 ya había tropezado con eso. Es el término más exacto que encontré para «qué fuentes de voz cuenta la etiqueta como positivas».
- **«The three sources of error can be isolated»** se sostiene para la discriminación y para la definición del objetivo, que aíslan los grupos. La calibración la aísla la comparación entre umbrales, no la anotación. Viene del v4 («lets the three causes be measured apart») y es contenido, así que no lo toqué.
- **La densidad.** El método y los resultados siguen cargando dos etiquetas, tres grupos, tres umbrales y dos subconjuntos de detectores. El lenguaje del área los nombra mejor pero no los reduce.
- **Lo que salió para entrar en cuatro páginas.** Cómo se usa cada familia como detector salió de la introducción y queda solo en 3.3. «Without rerunning the detectors» salió de la introducción y queda implícito en 3.3. Ninguno es una cifra ni una cita.

## Para Gabriel

- **PDF.** Está en el artefacto `paper-pdf` de la corrida [40789646426](https://github.com/gbibbo/claude-skills/actions/runs/40789646426), rama `prueba-desde-cero-vad` de `gbibbo/claude-skills`, y en `pdf_v5_n/paper/paper_v5.pdf` del scratchpad.
- **Qué se leyó y cómo.** El PDF del v4 se leyó con tu comentario (pasada 0) y encontró unos 60 lugares. Volví al esquema para hacer el glosario del área y escribí el v5 desde él, conservando el orden del v4. El PDF del v5 se leyó en seis pasadas de a un párrafo, cada una con una pregunta (la línea, lo que el lector tiene, cada oración en serio, el lenguaje del área con el v7 leído antes, el revisor apurado y el largo). Después hubo una lectura de control y esta lectura final.
- **Qué cambió.** El título, los nombres de las partes, el glosario y casi cada oración. La figura se regeneró con los mismos datos y el eje en los términos nuevos (`figs/grupos_v5.pdf`, de `tools/figura_grupos_v5.py`). `figs/grupos.pdf` queda intacta.
- **Qué decidís vos.**
  1. Si los nombres de las partes (discrimination, threshold calibration, target definition) y de los umbrales (oracle, cross-validated) te sirven.
  2. Si el título puede dejar afuera la TV o preferís dos líneas y otro recorte.
  3. Si el resumen puede quedar en 201 palabras.
  4. Si regenerar la figura con otro rótulo en el eje cuenta como cambiar contenido.
  5. Siguen abiertas las preguntas de `docs/PREGUNTAS.md`, sobre todo la 1.

## Lo que esta vuelta agrega a la lección

La skill ya tiene la lección de tu comentario (`referencias/indicaciones_gabriel.md`, 28 de octubre). Esta vuelta encontró cuatro cosas que no están ahí y que propongo agregar si lo aprobás. No toqué la skill porque es el objeto de la prueba.
1. **El glosario del área se arma también desde la tabla y la figura,** con las cantidades con que el área lee cada cifra (tasa de aciertos, tasa de falsas alarmas, prevalencia), y no solo desde los nombres de las partes. El glosario del esquema no las tenía y la pasada 4 las encontró en once lugares.
2. **Un término nuevo pide revisar sus argumentos.** Al pasar de «separate» a «discriminate» quedó «discriminates [clips] from live speech», que mezcla tipos.
3. **Renombrar las partes puede chocar con una palabra que el artículo ya usa.** «Sources of error» chocó con «separate sources» (la fuente de la voz) en la misma oración.
4. **El lenguaje del área no alarga el texto.** Lo alargó la precisión agregada en las pasadas, y el recorte salió de redundancias que ya estaban en el v4.

## Lectura de quien entrega

Hecha el 28 de octubre por la sesión que coordinó la prueba, leyendo de corrido las cuatro páginas del PDF de la corrida 40789646426, con la pregunta de Gabriel en mente (si el lenguaje es suficientemente científico) y siguiendo el argumento.

**Veredicto.** Se lee como un artículo de detección escrito por alguien del área, y la línea del v4 se mantuvo. Las partes son conceptos de la literatura (discrimination, threshold calibration, target definition). Las cifras se dicen con las cantidades de detección (hit rate, false-alarm rate, prevalence, oracle threshold, all-positive baseline), y las oraciones que el v4 decía con verbos de todos los días ahora tienen su predicado («conflates», «is threshold-independent», «invariant to the target definition»). El título es corto y nombra la pregunta. Coincido con la revisión de arriba en que sigue denso y el resumen es largo.

**Lo que vi y la revisión de arriba no dice.**
1. La introducción todavía abre con las familias de detectores, y el problema llega en la quinta oración, igual que en el v4. El resumen abre mejor.
2. El segundo párrafo de la introducción enumera «The first concerns… The second concerns… The third concerns…», que suena a lista más que a razonamiento.
3. Sigue la rama lateral de 4.1 sobre los modos de falla de los detectores que solo dan decisiones.
4. El párrafo de RQ2 del trabajo relacionado sigue juntando las probabilidades a priori, el umbral de 0,5 y el F1 maximizado.

**Lo que dice de la skill.** El v5 conservó el orden de párrafos del v4 y cambió el glosario, el título y cada oración. La pasada nueva del lenguaje del área y el glosario tomado de la literatura cambiaron el registro sin romper la línea. Es un caso y lo juzga el mismo modelo.
