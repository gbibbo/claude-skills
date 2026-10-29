# Lectura del v7, título, resumen e introducción

Hecha el 29 de octubre de 2026. **No se leyó un PDF.** Por el alcance de la prueba no se compiló, y cada pasada se hizo sobre el texto plano que saca `jurado.py extraer` del `.tex` (el mismo que verán los jueces), de a un párrafo y sin mirar lo que sigue. Lo que una lectura en PDF vería y esta no (cortes de columna, flotantes, el alto real del resumen) queda sin controlar. Los borradores intermedios están en `jurado/borradores/` (borrador 1 a 3) y el final en `jurado/v7.json`.

Las pasadas se hicieron en el orden de la skill. Las dos primeras sobre el borrador 1, y sus arreglos dieron el borrador 2. De la tercera a la sexta sobre los borradores 2 y 3, y sus arreglos dieron el texto final. Al final, una lectura completa de corrido del texto final.

## Pasada 1, la línea (borrador 1)

| Lugar | Qué sabe el lector ahora | Qué espera | Dónde se perdió | Por qué pasó | Qué se hace |
| --- | --- | --- | --- | --- | --- |
| Resumen, 1 y 2 | Que en una casa la voz de la TV es positiva o no según la aplicación, y que un benchmark dio cifras casi triviales | Por qué | En nada | | |
| Resumen, 3 y 4 | Que la cifra mezcla tres causas y que se reanaliza con la anotación separada | Qué se encontró en cada una | En nada | | |
| Resumen, 5 | Que «the four AudioSet taggers» separan bien | | Volvió atrás a buscar cuáles son los cuatro, porque no se habían presentado | Una palabra sin referente | Los etiquetadores se nombran donde aparecen («Four of the detectors, audio taggers trained on AudioSet») |
| Resumen, 7 | Que las falsas alarmas que quedan son de TV | | «Remaining» después de qué, y falsas alarmas con qué definición | Falta el paso que une la oración con la anterior | No se arregló hasta la pasada 3, que la ató al umbral oráculo |
| Resumen, 8 | | Qué hacer con esto | «Measuring each source of error… thus identifies the remedy» no le dice qué remedio necesitan estos detectores | La oración dice algo vacío, un método general en vez de lo que el resultado implica | Se cambia por lo que necesita un detector que se ve así |
| Intro 1 | Qué modelos se usan para detectar voz sin entrenar | Qué tiene de especial la casa | «The taggers, for instance» no se sabe ejemplo de qué | Muletilla | Sale |
| Intro 3 | El resultado del benchmark | Por qué no alcanza | La oración que lo presenta encadena la lista de los ocho detectores y la glosa del corpus con comas, y hay que releerla | El párrafo hace dos cosas en una oración, y es el desvío que los jueces llamaron «long chains of appositions» | Se parte y la lista sale de la introducción |
| Intro 4 | Las tres causas con su remedio | Cómo se separan | La última oración repite los remedios que cada rama ya dijo | Una idea dicha dos veces | Sale |
| Intro 5 | Los grupos y qué medida aísla cada causa | El abordaje | Los tres grupos van en otra cadena de aposiciones | La misma causa que en Intro 3 | Dos oraciones, primero los conteos y después los nombres |
| Intro 6 | El reanálisis y sus controles | Las preguntas | «Two choices limit the effect of selecting thresholds» no se cree para el bootstrap, que no quita sesgo | La oración dice algo falso para uno de sus dos casos | Cada control lleva su propio porqué |
| Intro 6, fin | | | «Three research questions follow, one per source of error» suena a formulario | Repite el armado de una oración del v7 de ERC-LM | Sale, las preguntas siguen sin anuncio |

La introducción del borrador 1 tenía 723 palabras antes de la RQ3, así que el corte de 750 de `jurado.py` dejaba la RQ3 afuera.

## Pasada 2, lo que el lector tiene (borrador 1)

| Lugar | Qué se usa | Si el lector ya lo tiene | Por qué pasó | Qué se hace |
| --- | --- | --- | --- | --- |
| Intro 5 | «live-speech clips» | No. El párrafo decía «the speech of the people present» y después usaba el término sin atarlo | El concepto llegó sin su nombre | «…the speech of the people present, which we call live speech» |
| Intro 5 | «TV» como fuente de CHiME-Home | A medias. La etiqueta del corpus es «video game or TV», y el texto decía solo TV | Una palabra nombraba menos de lo que el corpus anota | «TV or video-game audio, which we call TV» |
| Intro 4 | «source information» | No | Término sin glosa | La primera vez «information about the source of the speech» |
| Intro 5 | «deployed threshold» y, dos oraciones después, «default threshold» | Son lo mismo con dos nombres | Sinónimo | Solo «default threshold», como en el glosario |
| Resumen, cierre tentativo | «the target definition» | No, el resumen nunca lo presenta | Término del cuerpo en un texto que tiene que ser autocontenido | Se descartó ese cierre |
| Intro, todo | AUROC, BA, F1, AudioSet, VAD | Sí, son del área | | AUROC y BA se expanden una vez y sin definición. F1 y AudioSet no se explican |

## Pasada 3, cada oración en serio (borradores 2 y 3)

Se leyó cada oración sola y al pie de la letra, buscando en cada una si es verdad tal como está escrita. Los puntos 1 y 2 son redacciones que se consideraron y no llegaron al archivo, y se anotan porque la lectura literal fue lo que las paró.

1. «eight off-the-shelf detectors barely exceed…», considerada para el borrador 3. Falso para WebRTC VAD y los dos Whisper, cuyo F1 queda por debajo del clasificador que dice voz siempre. Quedó «none… clearly exceeds», que es verdad para los ocho.
2. Un cierre candidato decía que el F1 casi trivial de los etiquetadores «reflects their threshold». Es falso. El benchmark informó el F1 en el umbral que lo maximiza, así que el umbral por defecto no entra en esa cifra. Se descartó, y el cierre final dice qué puede necesitar un detector así, sin atribuirle esa causa al F1.
3. «raises the balanced accuracy of three detectors by up to 19 points». El tercero es Silero VAD, cuya ganancia tiene un intervalo de −3,8 a 20,0, que incluye el cero. Quedó «two taggers», E-PANNs y AST, cuyos intervalos no lo incluyen.
4. «The taggers' remaining false alarms» después de la oración del umbral validado. La cifra de 99 a 100 % está medida en el umbral oráculo, no en el validado. Quedó «At the oracle threshold».
5. «evaluated eight such detectors without retraining on CHiME-Home» tiene dos lecturas, sin reentrenar sobre CHiME-Home o evaluados sobre CHiME-Home. Se reordenó para que «on CHiME-Home» vaya con «evaluated».
6. «CHiME-Home, recordings of a family home that annotate…». Las grabaciones no anotan, anota el corpus. Se volvió a «which annotates».
7. La cuenta de Lipton cubría solo la definición con la TV positiva. Leída en serio, la oración dejaba sin respaldo la mitad del «Under either target definition». Se agregó el 0,806 de la otra definición.
8. «source» nombraba dos cosas en párrafos vecinos, las fuentes de error y la fuente de la voz. Las primeras pasaron a «causes of error», también en el título.
9. «Other applications need not reject it» es verdad, pero no tiene ejemplo. El contenido prohíbe inventar la aplicación (PREGUNTAS 2), así que queda así y va a la revisión.
10. Las tres causas no se presentan como etapas de un mecanismo. El párrafo dice que pueden pasar y qué remedio pide cada una, y la tercera es de la evaluación («TV speech that the target definition labels negative»). Así se evita el defecto del v2 de la prueba («successive stages»).

## Pasada 4, el lenguaje del área

Antes se releyeron los resúmenes e introducciones de análisis del corpus (2302.10014, 2602.06823 y 2410.16130) y los fragmentos del v7 de ERC-LM en `referencias/ejemplo_erclm_v6_v7.md`. Después, oración por oración, qué concepto expresa y si lo dice con el predicado del área.

| Antes | Después | Qué cambia |
| --- | --- | --- |
| «take TV speech for a command» | «treat TV speech as a command» | El giro idiomático del área |
| «while the decision threshold does not match their distribution» | «while the threshold is miscalibrated» | El término que el lector ya tiene |
| «allows the three to be separated» | «makes these three causes of error separable» | El predicado que nombra la propiedad |
| «measures discriminability independently of the definition» | «is invariant to the definition and measures discriminability» | La propiedad de la medida con su nombre |
| «keep threshold selection from inflating the results» | «avoid the optimistic bias of selecting a threshold on the evaluated clips» | El sesgo tiene nombre |
| «the best threshold» (en notas) | «the oracle threshold» | Término del área, ya en el glosario |

Quedaron los términos del glosario (discriminability, threshold calibration, target definition, all-positive baseline, oracle threshold, cross-validated threshold, cluster bootstrap, false alarm) y los predicados «conflates», «isolate», «exceeds», «is invariant to». `control_tex.py --prohibidos` no encuentra ninguno de los prohibidos.

## Pasada 5, el revisor apurado

**Primera oración del resumen**, leída junto a las primeras oraciones de `docs/GENERO.md`. Se probaron tres.
- «In homes, speech detectors must separate live speech from household sounds and, for some applications, from speech played by a television (TV).» Trae dos ideas y 23 palabras, y la segunda mitad es la única que importa.
- «Evaluating speech detectors in homes is complicated by television (TV) audio…» Al pie de la letra es falsa para las casas sin TV, el mismo defecto que la apertura del v2 de la prueba.
- **Elegida.** «Whether a speech detector in a home should respond to television (TV) speech depends on its application.» Nombra la tarea con su término, afirma algo preciso que el resto necesita (la clase positiva depende de la aplicación), no tiene «may» ni referentes vagos, no trae cifras y tiene 17 palabras. Puede abrir otro artículo del mismo tema, como casi todas las del corpus.

**Primera oración de la introducción.** Sitúa el área con citas y nombra tres maneras de detectar voz sin entrenar sin afirmar una taxonomía de «families», que fue el defecto del v2.

**El título.** «Separating Discriminability, Threshold Calibration and Target Definition in Off-the-Shelf Speech Detection on Domestic Audio» no decía qué se separa de qué. Quedó «Discriminability, Threshold Calibration and Target Definition as Causes of Error in Off-the-Shelf Speech Detection at Home», que nombra las tres partes, qué son y el objeto.

**Título, resumen e introducción solos.** El lector apurado se lleva el problema (una cifra casi trivial que no dice por qué), por qué importa (remedios distintos), qué se encontró (separan bien, el umbral cuesta y se recupera, queda la TV) y qué hacer con un detector que se ve así. Las figuras y la conclusión no existen en esta prueba.

## Pasada 6, el largo

| Versión | Resumen | Introducción |
| --- | --- | --- |
| Borrador 1 | 189 | 723 y la RQ3 cortada |
| Borrador 2 | 186 | 736 y la RQ3 cortada |
| Borrador 3 | 183 | 744 |
| Final | 173 | 711, después de sumar en la lectura de entrega qué es nuevo frente al benchmark |

Salieron la frase sobre la mAP de los etiquetadores (va al trabajo relacionado), la lista de los ocho detectores (va al método), la repetición de los remedios, la cláusula «and is therefore an upper bound», el anuncio de las preguntas y «for instance». No se recortaron las tres huellas, la cuenta de Lipton ni el porqué del umbral validado y del bootstrap. El resumen queda tres palabras por encima del tope provisorio de 170, que la plantilla mide por altura y no se pudo medir sin compilar.

## Lectura final de corrido

Se leyó el texto final entero, de corrido, como un revisor del área. No encontró dónde volver atrás ni un término usado antes de tenerlo. Quedan tres lugares donde el lector se frena sin perderse, que van a la revisión.
- «clearly exceeds», un adverbio donde la introducción tiene la cifra.
- «near-baseline F1» y «speech-source information» en el cierre del resumen, dos compuestos apretados por el largo.
- El párrafo de las huellas (Intro 4 del texto final), 172 palabras con tres medidas, el más pesado.

## Imagen del problema al final de cada sección

- **Resumen.** Ocho detectores parecen no servir en una casa con TV, pero esa cifra mezcla tres causas, y medida cada una donde actúa resulta que los etiquetadores separan bien la voz en vivo, pierden por el umbral por defecto y se confunden con la voz de la TV.
- **Introducción.** Una cifra casi trivial y con prevalencia alta no dice si un detector no tiene información, tiene el umbral mal puesto o responde a la voz que la definición cuenta como negativa, y la anotación separada de CHiME-Home permite medir cada causa en el grupo de fragmentos donde actúa, con una pregunta por causa.

## Lo que cambió en el esquema

Intro 1 e Intro 2 del esquema quedaron en un párrafo, el escenario, porque al salir la frase de la mAP lo que quedaba de Intro 1 era una oración suelta. Lo demás siguió el esquema. El glosario sumó «causes of error» y prohibió «sources of error».

## Rasgos

`python -I <skill>/scripts/jurado.py rasgos --corpus corpus_genero --candidatos jurado/v7.json`, sobre el texto final. Sale con código 0, ningún rasgo fuera del 5 al 95 % de los 24 publicados. La tabla está en `docs/GENERO.md`.
