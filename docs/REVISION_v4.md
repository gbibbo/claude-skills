# Revisión del v4

Leído entero el 28 de octubre de 2026, de corrido, en el PDF de la corrida [40777656197](https://github.com/gbibbo/claude-skills/actions/runs/40777656197) (`paper/paper_v4.pdf` del artefacto `paper-pdf`), como lo leería un revisor exigente de ICASSP y como lo va a leer Gabriel. Lo escribió y lo leyó la misma sesión, que es el mismo modelo, así que esta lectura no reemplaza la de Gabriel. Las cinco pasadas y las dos lecturas de control están en `docs/LECTURA_v4.md`.

## Veredicto

El v4 se sigue como una línea. Abre con una observación (ningún detector supera por más de 0,055 el F1 de responder siempre «speech»), de ahí pasa a la pregunta (tres causas con remedios distintos), después a cómo se separan (tres grupos de fragmentos) y a tres preguntas. Los resultados las contestan en orden, y cada subsección dice a quién sigue la siguiente. Es más claro que el v3 porque cada concepto entra una vez, con un solo nombre y cuando el lector lo necesita. Sigue siendo un texto denso. El material obliga a sostener dos etiquetas, tres grupos, tres umbrales y dos subconjuntos de detectores, y el v4 los presenta mejor pero no los hace menos. Suena a un colega del área. No suena ingenuo y no tiene oraciones vacías que yo haya encontrado, pero tampoco es elegante.

## Lo que funciona

- **El comienzo.** El resumen y la introducción van de lo que hacen los detectores a la pregunta, y no de una taxonomía a los datos. En el v3 el problema llegaba en la sexta oración de nueve. En el v4 llega en la cuarta, y la taxonomía sale de la observación.
- **Un nombre por cosa.** Las tres causas tienen un nombre que se entiende sin definir («ranking», «threshold», «TV speech») y el mismo en la intro, el trabajo relacionado, los encabezados y la conclusión. El v3 las describía en un párrafo y les ponía otro nombre en el siguiente («decision rule», «definition»).
- **Los grupos antes que las huellas.** El lector conoce los fragmentos de voz en vivo, solo TV y fondo antes de que alguna medida los use.
- **A quién sigue la línea.** El método nombra una vez a los cinco detectores con puntaje y a los tres que dan decisiones, y el final de 4.1 dice que RQ2 sigue solo a los primeros. El v3 cambiaba de sujeto oración por oración.
- **La convención de la etiqueta.** Se fija una vez en el método («Unless stated otherwise, …»). Las oraciones de resultados dejaron de cargar «under the live-speech label» y «at the best threshold» en cada cifra.
- **Las bisagras.** Cada cambio de foco dice qué lo provoca («Only the five detectors with scores have a threshold to move», «The three losses have different causes», «An application that may count TV as speech would use the live-or-TV label, but…»).
- **La conclusión.** Abre con la respuesta de conjunto, que para los etiquetadores el F1 bajo viene de la TV y, en dos de ellos, del umbral, y no de falta de evidencia.

## Lo que no, y por qué

- **El resumen tiene 186 palabras** contra el tope provisorio de 170 (`docs/PREGUNTAS.md`, 3). Cada recorte que probé sacaba un referente que el lector necesita, por ejemplo contra qué se pierden los 18 y 19 puntos o por qué uno de esos dos detectores pierde. Con la plantilla oficial el límite es de altura, y hay que medirlo ahí.
- **El largo está justo.** Con la aproximación a dos columnas el cuerpo llena la página 4 sin margen. Con `spconf.sty` puede sobrar o faltar espacio.
- **La figura 1 se imprime en la página 4,** y 4.1 la cita desde la página 3. El lector tiene que adelantarse para ver las proporciones por grupo. Su leyenda se entiende sola, así que no se pierde, pero tiene que dar vuelta la página.
- **El trabajo relacionado de RQ1** sigue sin decir qué encontraron Dinkel et al., solo qué hicieron. Una afirmación nueva sobre ese trabajo pide verificarla en la fuente, y la prueba no deja agregar contenido.
- **Densidad en 4.2.** El primer párrafo encadena cinco cifras de pérdida, porque las cinco son el resultado. Se lee, pero es el párrafo más parecido a una tabla.
- **Una apertura casi de manual.** La primera oración del trabajo relacionado de RQ2 («The threshold that a classifier needs changes with the class priors of the data») es sabida por un lector de ICASSP. Está ahí porque nombra el mecanismo que estudió Saerens, y la dejé así. Un revisor podría marcarla.

## Para Gabriel

- **PDF.** Está en el artefacto `paper-pdf` de la corrida [40777656197](https://github.com/gbibbo/claude-skills/actions/runs/40777656197), rama `prueba-desde-cero-vad` de `gbibbo/claude-skills`, y en `pdf_v4_i/paper/paper_v4.pdf` del scratchpad. Las imágenes de página están en `pdf_v4_i/pages/`.
- **Qué se leyó y cómo.** El PDF del v3 se leyó de corrido con tu comentario (pasada 0). Con eso volví a la historia y al esquema y escribí el v4 desde ahí, sin partir del texto del v3. El PDF del v4 se leyó cinco veces de a un párrafo, cada vez con una pregunta, en este orden. La línea, lo que el lector tiene, cada oración en serio, el revisor apurado y el largo. Después hubo dos lecturas enteras de control. Cada problema tiene su causa escrita antes del cambio.
- **Qué cambió.** El orden de la introducción y del resumen, los nombres de dos partes, dónde se presentan los grupos y las convenciones, las bisagras, la oración de conjunto de la conclusión y casi todas las oraciones. Los datos, las cifras, la tabla, la figura y las citas son los del v3, y lo comprobé comparando el `.tex` del v3 y el del v4. Los únicos números nuevos son 0,055, que es 0,861 menos 0,806, y el «18» del resumen, que redondea el 18,0 del cuerpo.
- **Qué decidís vos.**
  1. Si «threshold» y «TV speech» como nombres de la segunda y la tercera parte te sirven en lugar de «decision rule» y «definition».
  2. Si el resumen puede quedar en 186 palabras o hay que bajarlo a 170, y qué sale en ese caso.
  3. Dos recortes de detalle que hice para entrar en cuatro páginas. Salió «as well as on clean and noisy speech» de la descripción de Dinkel et al., y salieron los ejemplos de clases de AudioSet («Speech», «Child speech, kid speaking», «Singing»). No son cifras ni citas, pero si los considerás contenido, vuelven.
  4. Siguen abiertas las preguntas de `docs/PREGUNTAS.md`, sobre todo la 1 (la cita del benchmark y el encaje con el artículo ya publicado).
- **La lección de tu comentario** está en `docs/COMENTARIOS_GB_v3.md`. La lectura de una oración por vez no reemplaza a la lectura de corrido, porque lo que hace poco lineal a un texto está entre las oraciones. No la asenté en `referencias/indicaciones_gabriel.md` de la skill porque la skill es lo que se está probando. Si querés, la agrego.

## Lectura de quien entrega

Hecha el 28 de octubre por la sesión que coordinó la prueba, leyendo de corrido las cuatro páginas del PDF de la corrida 40777656197, como un lector que sigue el argumento y sin la lista de la skill en la mano.

**Veredicto.** Es la primera versión de la prueba que pude leer de punta a punta sin volver atrás. El resumen y la introducción van de una observación (ningún detector le gana por más de 0,055 de F1 a responder siempre «speech») a por qué esa cifra no alcanza (tres causas con remedios distintos), a cómo se separan (los tres grupos de clips) y a las preguntas. Cada subsección de resultados termina diciendo qué deja abierto para la siguiente, y la conclusión vuelve a la cifra del comienzo y dice de dónde salen los errores. Coincido con la revisión de arriba en que es denso y no elegante.

**Lo que vi y la revisión de arriba no dice.**
1. La introducción todavía abre con la taxonomía («Pretrained voice activity detectors (VADs), speech recognisers and audio taggers can all serve as speech detectors…»), y la observación que plantea el problema llega en la quinta oración. El resumen abre mejor que la introducción.
2. El primer párrafo de la introducción tiene ocho oraciones y cinco cifras. Se sigue, pero pide atención.
3. En 4.1, el párrafo sobre por qué fallan la WebRTC VAD y Whisper (frames independientes, transcripciones que faltan, alucinaciones) es una rama lateral con dos conjeturas. La respuesta a RQ1 no la necesita.
4. El párrafo de RQ2 del trabajo relacionado junta tres cosas, las probabilidades a priori, el umbral de 0,5 y el F1 maximizado. La tercera es la que conecta con la introducción y queda al final.

**Lo que dice de la skill.** Del v3 al v4 no cambió el contenido ni la sesión, que es el mismo modelo. Cambió el plan. La sesión leyó primero el v3 entero de corrido, escribió la historia sin mirarlo, rehízo el esquema y escribió desde ahí, y después hizo cinco pasadas con su reflexión escrita. Ese cambio produjo lo que las reglas no habían producido, un texto que se sigue como una línea. Es un solo caso y lo juzga el mismo modelo, así que vale lo que diga Gabriel.
