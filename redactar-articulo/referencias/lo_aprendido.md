# Lo aprendido

Lo que dejaron las reflexiones sobre cada versión del artículo de ERC-LM y de la prueba desde cero, ordenado por tema. Se consulta en el paso de reflexión de una pasada (`SKILL.md`, «Las pasadas»), para nombrar y entender un problema que la lectura ya encontró. No es una lista para escribir con ella al lado ni un control de cumplimiento. Hasta el 28 de octubre de 2026 este texto era el cuerpo de la skill, y un borrador escrito con él cumplía las reglas y aun así era poco claro y poco lineal.

Donde dice «el proceso» o «el paso 8», hoy es el plan de `SKILL.md`, «Antes de entregar».

## La preparación, en detalle

1. **La ficha del artículo.** Todo lo propio del artículo vive en `docs/FICHA_articulo.md` del proyecto y no en esta skill. Ahí van el lugar de publicación y sus límites, la relación con trabajos propios previos, las partes, las preguntas, el glosario vigente, el vocabulario congelado, cómo se compila y se controla y dónde se deja el PDF para Gabriel. Si no existe, se crea desde `plantillas/FICHA.md` y lo que falte se le pregunta a Gabriel antes de escribir. Si Gabriel no está, cada pregunta va a `docs/PREGUNTAS.md` con el valor elegido mientras tanto y dónde pesa, el valor se marca **[provisorio]** en la ficha y se sigue. La primera pregunta es siempre si estos resultados ya se publicaron o se enviaron a otro lugar, porque la respuesta puede invalidar el artículo entero.
2. **La compilación.** El artículo se lee y se controla en PDF, nunca en el `.tex`. Si el repo no compila, se copian `plantillas/articulo_icassp.tex` (o el esqueleto del lugar) a `paper/` y `plantillas/paper.yml` a `.github/workflows/`, que compila en GitHub sin LaTeX local. El estilo oficial del lugar (para ICASSP, `spconf.sty` e `IEEEbib.bst` del kit de autores) va en `paper/`. Sin él el esqueleto da una aproximación que sirve para trabajar, y el límite se confirma con el kit antes de enviar.
3. **El ejemplo trabajado.** Antes del primer borrador de un artículo nuevo se lee `referencias/ejemplo_erclm_v6_v7.md`. Es la vara del nivel, no una plantilla de partes ni de encuadre. Muestra una corrección, y el camino desde los resultados está en «Del material al argumento».
4. **El lugar de publicación.** Si es nuevo, se estudian tres o cuatro artículos muy citados de ese lugar (sección «Cómo estudiar artículos de ejemplo»).
5. **Las reglas del proyecto** (su `CLAUDE.md`) se suman a las de acá.
6. **Si el repo no tiene esta skill,** se copia la carpeta desde `gbibbo/claude-skills` como dice su `README.md`.

## Del material al argumento

Agregado el 27 de octubre, después de la prueba desde cero. Por qué. La skill nació corrigiendo un artículo cuyos resultados ya estaban auditados, y en un artículo nuevo la mitad del trabajo es entender el material. En la prueba, sin esta auditoría el artículo habría presentado como hallazgo un F1 de 0,97 que era el de responder siempre «speech», porque el 94,5 % de los clips eran positivos.

Antes del esquema, en un artículo que empieza desde resultados, se hace esto y se deja por escrito en `docs/MATERIAL.md`.

1. **Cada cifra que va a citarse se recalcula** desde los datos más crudos disponibles con un script propio en `tools/`, y se anota qué script y qué salida la producen. Un número del cuerpo sin fuente no entra.
2. **Cada métrica se compara con la regla trivial y con el azar.** La regla trivial responde siempre la clase mayoritaria. Si una cifra no supera a la regla trivial, no es un resultado sino una propiedad de la métrica o de los datos, y eso puede ser el hallazgo.
3. **Se lee cómo se produjo cada número** (código, configuración, etiquetas), sin ejecutar lo que no es confiable. Se buscan respaldos silenciosos (un modelo que no cargó y devuelve una constante), transformaciones que cambian la escala (una sigmoide sobre una probabilidad, un softmax sobre clases que no son excluyentes) y metadatos que no coinciden con lo que se corrió.
4. **Cada resultado lleva sus explicaciones posibles** y la prueba que separa cada una (punto 7 de «La línea de razonamiento»).
5. **Se distingue lo que se fijó antes de ver los datos de lo exploratorio.** Si todo es exploratorio, el artículo lo dice y lo defiende como pide «Método».
6. **Se busca el hallazgo central** y el camino de la entrada a la medida, y de ahí salen las partes («Las partes y los términos», punto 2).
7. **Se controla el cierre.** Cada pregunta tiene un resultado que la contesta y cada resultado del cuerpo contesta una pregunta. Lo que no contesta ninguna va al apéndice o sale. Lo que el material no puede contestar se dice como límite o como pregunta a Gabriel (por ejemplo, si se puede volver a correr algo).
8. **La skill escribe la prosa, no decide el contenido.** El aporte se escribe en una frase, con lo que se sabía antes. Si la auditoría deja dudas sobre él (ya publicado por los mismos autores, un resultado central que depende de una falla del material, medidas sin resolución suficiente), se le avisan a Gabriel aparte. El contenido no se cambia por eso. La prosa dice lo que el contenido sostiene, sin inflarlo, y presenta lo conocido como conocido, por ejemplo que con 94,5 % de positivos el F1 de responder siempre que sí es 0,97. Indicación de Gabriel del 28 de octubre, que corrige una versión de este punto que pedía no redactar si el aporte era débil. Por qué. La skill se encarga de la prosa y no del contenido. El contenido son los datos, los resultados y lo que se afirma de ellos. Qué va en cada sección, el título, el largo y el orden son prosa. En el v3 de la prueba, la sesión dejó en el trabajo relacionado un catálogo de detectores porque lo tomó como contenido fijo.

Si la auditoría encuentra fallas en el código o en los datos de un trabajo ya publicado, se le avisan a Gabriel aparte, con la evidencia, porque pueden importar más que el artículo nuevo.

## Prosa

Reglas de Gabriel para todo lo que escribe, el artículo en inglés y los documentos de trabajo.

- Prosa sobria y directa. Sin guiones largos, sin punto y coma, sin dos puntos en prosa expositiva y sin frases de relleno. Cada palabra tiene que sobrevivir a la prueba de borrarla. En el `.tex` los rangos con `--` se mantienen. Se controla con `scripts/control_tex.py --prosa`, porque un `grep` a mano se saltea líneas.
- **Rigor terminológico antes que brevedad.** Cada término científico se usa con su sentido exacto y se define por su mecanismo, qué entra, qué sale, qué cambia y qué no. Si hacen falta un par de líneas más para que un enunciado sea exacto y claro, se usan. Resumir hasta no decir nada es peor que ocupar espacio. Indicación del 27 de octubre.
- Sujeto y verbo juntos y la acción en el verbo.
- Lo conocido antes que lo nuevo y lo importante al final de la frase.
- Sin pronombres ambiguos, muletillas ni intensificadores.
- La palabra precisa en vez de la general.
- Las palabras que el sistema estudiado responde o produce van entre comillas («'yes' or 'no'», «'speech'»).

## El registro, el lector es un par

Indicación de Gabriel del 27 de octubre sobre el borrador de la prueba desde cero. «Suena a tonto, cuando el que escribimos juntos sobre ERC-LM no suena a tonto.» Ya lo había dicho sobre el v6. «La gente a la que le estamos hablando no es estúpida y necesita que seas exacto en el uso de la terminología científica.» Por qué. Contra el v7, el borrador definía nueve cosas que cualquier lector de ICASSP sabe (el v7, dos), usaba 31 palabras llanas donde había un término técnico (el v7, 12, casi todas «hear», que el v7 define), ponía seis etiquetas «(hypothesis)» o «(evidence)» en el texto (el v7, ninguna) y copiaba tres oraciones enteras del v7. El largo de las oraciones era casi el mismo (23,5 y 25 palabras), así que el problema no era el ritmo.

El lector es un investigador del área del lugar de publicación, y el texto le habla como a un par.

1. **No se explica lo que el lector sabe.** En ICASSP no se definen F1, AUROC, precisión, umbral, VAD, AudioSet ni Whisper, ni se explica que un puntaje necesita un umbral para volverse decisión. Se define solo lo que el lector no puede saber. Eso es lo que el artículo inventa (sus partes, sus reglas, su notación), un objeto de un subcampo vecino, con una cláusula, y la jerga de una comunidad chica, que se reemplaza. La sigla de una métrica conocida se expande una vez y sin definición. Las indicaciones sobre «Task LoRAs» y Qwen2-Audio pedían glosar lo que el lector no conoce, nunca lo que conoce.
2. **Nada de verdades obvias.** Una oración que el lector ya sabía («Devices that listen in homes must know when a person speaks», «A score becomes a decision only through a threshold») no informa y hace sonar ingenuo al texto. Cada oración afirma algo específico de este trabajo o prepara una afirmación específica.
3. **Términos técnicos, no imágenes cotidianas.** «A television that also talks», «telling a person in the room from a loudspeaker», «a hearing problem» y «almost perfectly» dicen con palabras de la calle lo que tiene nombre técnico o número («television audio that contains speech», «separating live from reproduced speech», «AUROC 0.985»). Un verbo que humaniza al sistema («hear») va solo si el artículo lo define, como el v7, que lo ata a la evidencia en la representación.
4. **La fuerza de una afirmación la dice el verbo.** «shows», «is consistent with», «suggests», «we conjecture», «remains untested». Las etiquetas «(evidence)», «(inference)» y «(hypothesis)» son de los documentos de trabajo y nunca van en el artículo.
5. **El ejemplo fija el nivel, no las palabras.** No se copian oraciones del v7 («The three questions dictate four choices», «This leads to three research questions, one per step»). Cada artículo encuentra sus propias oraciones, y una estructura repetida de memoria suena a formulario.
6. **Un defecto de nuestro propio montaje no es un hallazgo.** Si la auditoría encuentra un error en el código que produjo los números (una sigmoide de más, un softmax donde va una sigmoide), se corrige y se vuelve a medir antes de escribir, o se le pregunta a Gabriel. Presentar como resultado sobre los sistemas un error de nuestro envoltorio hace que el artículo entero suene ingenuo.

`referencias/ejemplo_registro.md` muestra oraciones del borrador de prueba al lado de cómo las diría un par.

## Cada oración se toma en serio

Indicación de Gabriel del 28 de octubre sobre el v2 de la prueba desde cero, que ya cumplía la estructura y el registro y pasaba los contadores. «Mirá cómo empieza. Tomate en serio cada frase que está escrita y verás que la reacción natural es "what the fuck is this shit?".» Por qué. Leídas al pie de la letra, casi todas las oraciones del comienzo eran falsas, vacías, obvias o imposibles de entender donde aparecían. Se habían escrito para cumplir reglas y no para decir algo verdadero (`referencias/ejemplo_lectura_literal.md`).

Cada oración se lee sola y al pie de la letra, como la leería un experto que no le perdona nada al texto, y se le hacen estas preguntas.

1. **¿Es verdad tal como está escrita?** Hay que mirar los cuantificadores («in domestic recordings», «no off-the-shelf detector», «all»), las clasificaciones («come from three families») y las secuencias («successive stages»). Si es verdad solo con una salvedad que no está escrita, es falsa.
2. **¿Cada término tiene un referente que el lector ya tiene en ese punto?** Una convención («when TV counts as speech») no se usa antes de presentarla, tampoco en el resumen.
3. **¿Le dice al experto algo que no sabía?** Un hecho conocido puede motivar, y entonces se presenta como conocido. Nunca va como hallazgo ni como conclusión («set thresholds on held-out sessions»).
4. **¿Alguna palabra nombra dos cosas en la misma oración?** Por ejemplo «scores» para las métricas y para la salida del detector.
5. **¿Es una metáfora que pasa por afirmación técnica?** «Leaves its own trace in the measures», «a definition that the detector cannot follow». Las palabras que en otro artículo tenían un referente preciso no se trasplantan.
6. **¿Supone algo que no se estableció?** «The failures», «a detector fails», antes de mostrar que fallan.
7. **¿Es una tautología?** «Whether TV speech counts as speech», «a poor ranking lowers AUROC» cuando el ordenamiento se definió por el AUROC.
8. **¿Cuántas ideas nuevas trae?** Una oración que presenta a la vez el corpus, una convención, sistemas sin nombrar, una propiedad de la métrica y una descomposición no se puede leer.
9. **¿Es gramatical y se lee de corrido?** Una oración que hay que releer para encontrar a qué se refiere un pronombre («something other than what raises them») o cuyo armado se rompe («such as a media-sound detector like that of Papayiannis et al. provides») se reescribe. Agregado el 28 de octubre, de la revisión del v3 de la prueba.

Si una oración provoca «what is this?», se reescribe sin cambiar el contenido. Puede pasar a decir lo que el contenido sí sostiene, a presentar lo conocido como conocido o a salir. La lectura literal del resumen y de la introducción se hace oración por oración y queda escrita en la revisión d«Antes de entregar» de `SKILL.md`. Del resto se marcan las oraciones que fallan.

## La línea de razonamiento

Indicación de Gabriel del 26 de octubre, después de que una introducción dijera «A fine-tuned gain can come from three places» sin haber mostrado antes por qué son tres. Una explicación que llega después no alcanza, porque el lector no puede seguir avanzando con una afirmación que no se sostiene.

1. **Cada afirmación se sostiene en el momento en que aparece,** con lo ya dicho o con su evidencia en la misma frase. Si una clasificación («tres lugares», «dos causas») se deriva de algo, primero va la derivación y después la clasificación.
2. **Cada concepto nuevo llega con su porqué.** Antes de presentarlo, el texto muestra el problema que resuelve o la pregunta que lo pide. Después dice qué es.
3. **Cada cambio de foco nombra el resultado que lo provoca.** «Since the bias is a letter preference, …». Sin esa bisagra el lector siente un salto.
4. **Lo que nació de un resultado se presenta después de ese resultado.** Un análisis exploratorio motivado por un hallazgo se define en resultados, justo después del hallazgo, y no en el método antes de que el lector sepa para qué sirve. Un hecho del montaje que se descubrió explicando un resultado (por ejemplo, qué escala tiene el puntaje de un sistema) es otra cosa, porque describe lo que se midió. Va al método, y su efecto va a resultados como causa del número.
5. **Las ramas laterales salen del cuerpo.** Si un resultado no es un paso de la línea, va al apéndice o se elimina.
6. **El cuerpo se entiende sin el apéndice.** El artículo es autocontenido en las páginas del cuerpo. El apéndice solo agrega detalle, y ningún paso del argumento, ninguna definición ni ningún número necesario vive solo allí. El cuerpo no remite al apéndice.
7. **Ningún resultado va solo como número.** Regla de Gabriel del 25 de octubre para todo el trabajo, porque un número sin su causa no mejora ni el sistema ni el artículo. Va con su causa y con cuánto se sabe de ella (evidencia, inferencia o hipótesis), que en el artículo se dice con el verbo y no con una etiqueta («El registro», punto 4). Antes de afirmar una causa se listan las explicaciones que el sistema admite y la prueba que separa cada una.
8. **Cada «so», «therefore» y «thus» es una inferencia válida.** Se lee cada conector y se pregunta si lo que sigue se deduce de lo anterior. En la prueba desde cero, el resumen decía que, como ningún detector superaba el F1 de responder siempre «speech», las medidas agregadas no distinguían tres causas. Lo primero solo muestra que el F1 no informa con esa etiqueta. Agregado el 28 de octubre.

## Las citas no le enseñan nada al lector

Indicación de Gabriel del 26 de octubre, después de que un borrador usara como insumo trabajos citados sin decir qué habían encontrado. El ejemplo fue un artículo propio todavía en revisión, citado como si su resultado fuera un hecho («A psychometric evaluation found that a task LoRA improves…») y como fuente del diseño de los datos sin decir cuál era ese diseño. Que un trabajo esté citado no quiere decir que el lector sepa de qué trata.

1. **La narrativa se construye desde cero.** Cada vez que un trabajo citado sirve de insumo, en ese mismo lugar se dice qué hizo o qué encontró y qué tomamos de él. La forma es «X found that…, so we use Y» o «X reported…, and we…». Nunca «as shown in [5]» ni un número o un diseño que solo está en la cita.
2. **Lo que dice otro trabajo es una afirmación de ese trabajo,** no un hecho general. Se escribe «reported», «found in its benchmark», con su alcance (qué modelo, qué datos). Si el artículo necesita la premisa como hecho, la muestra con sus propios datos.
3. **Un trabajo propio que no está aceptado vale menos que uno publicado.** Sus resultados no se dan por universales ni por conocidos. Si nuestro diseño viene de él, se describe el diseño entero en nuestro texto, y se dice qué se reprodujo y qué no.
4. **Los corpus, modelos y herramientas citados llevan una glosa de una cláusula** la primera vez («VoxConverse, multi-speaker recordings with diarisation labels»), y si importa, por qué se eligieron («a widely used open model»). Salvo los que cualquier lector del lugar conoce, como AudioSet o Whisper en ICASSP («El registro», punto 1).
5. **Una cita como apoyo de una interpretación** dice qué mostró el trabajo citado y en qué se parece a lo nuestro, o remite con glosa a la sección donde se contó.
6. **Cada afirmación atribuida a un trabajo se verifica contra su fuente primaria** (el artículo, su repositorio o su página oficial) antes de escribirla, con la cita textual o el lugar exacto, en `docs/CITAS_v<N>.md`. El bibtex sale de la fuente (DOI, arXiv, DBLP), nunca de memoria. Lo que no se verifica no se escribe y queda como `\todo{}`. Nunca se inventa una cita. Un subagente puede juntar la evidencia, pero no cuenta como revisión. Agregado el 27 de octubre. Por qué. En la prueba desde cero, verificar corrigió cuatro afirmaciones y sacó dos que no tenían respaldo.
7. **Doble ciego.** Un trabajo propio o de coautores se cita en tercera persona como cualquier otro, y la ficha dice cuáles son. El código propio se ofrece con un enlace anónimo.
8. **Cada enunciado se sostiene sin la referencia.** La cita prueba que el enunciado es verdadero, no lo explica. Si para entender por qué algo es así hay que abrir el trabajo citado, la razón se escribe en la oración y la cita queda como evidencia. Indicación de Gabriel del 3 de noviembre de 2026, sobre «unlike frame-level voice activity detection [2, 3]» en el v9 de ERC-LM.

## Las partes y los términos

Indicación de Gabriel del 26 de octubre, después de que un borrador planteara tres lugares en la introducción y siguiera con seis subsecciones de resultados, cinco lecciones y una conclusión que no volvía a los tres. Un lector sigue mejor un artículo que se puede dividir en pocas partes reconocibles que reaparecen siempre en el mismo orden.

1. **Un número de partes, tres o cuatro como mucho, de punta a punta.** Se problematizan X cosas, el trabajo relacionado se ordena en X, se hacen X preguntas, el método tiene X pruebas, las hipótesis se agrupan en X, los resultados tienen X secciones y la conclusión X respuestas y X controles. Siempre en el mismo orden y con los mismos nombres. Lo común a todas (datos, modelo, estadística) va aparte y no cuenta como parte.
2. **Las partes salen del mecanismo, no de la lista de experimentos.** Se describe el camino que recorre la entrada hasta la salida que se mide (los pasos de una decisión, las etapas de un sistema, los lugares donde puede nacer el efecto) y se elige la partición en la que cada pieza se puede intervenir por separado. Para cada parte se escribe **la huella que deja en las medidas un error en ella**. En ERC-LM las partes eran criterio, lectura y representación. Un criterio mal puesto baja la exactitud y deja intacto el ordenamiento (AUROC), una lectura pobre baja el ordenamiento aunque los estados tengan la evidencia, y una representación sin evidencia limita toda lectura. Esa huella es lo que vuelve contestables las preguntas y lo que permite contar los resultados como historia («si fallara X veríamos Y»). Si no se puede escribir la huella de una parte, los datos no van a poder contestar su pregunta. Las partes de ERC-LM no son una plantilla, y tampoco lo son su título ni su par de medidas (BA contra AUROC). La descomposición se dice como es. Si una parte no es una etapa del mecanismo, no se la llama etapa, y el número de partes no se fuerza. En la prueba desde cero, sobre un benchmark de detectores de voz en una casa, la sesión copió el armado de ERC-LM con ordenamiento, regla de decisión y definición de voz. Escribió «The three causes act at successive stages of a clip-level decision», que es falso para la tercera, porque la definición de la etiqueta pertenece a la evaluación y no al detector. En un estudio comparativo sin un mecanismo único, las partes pueden ser las preguntas que el lector necesita contestar (Hershey ordena su artículo por tres), cada una con la medida que la contesta. Las métricas que no son un paso del mecanismo (velocidad, tamaño) van como lo común o salen del cuerpo si no mueven el argumento.
3. **Las preguntas de investigación llevan rótulo y el rótulo reaparece** (RQ1, RQ2…) en el trabajo relacionado, el método, las hipótesis, los encabezados de resultados y la conclusión, para que el lector sepa en cada momento de qué pregunta se está hablando. Indicación de Gabriel del 26 de octubre.
4. **Un término por concepto en todo el texto, también en tablas, figuras y leyendas.** Antes de redactar se escribe el glosario con el término elegido y los que quedan prohibidos. Un término no puede nombrar dos cosas. La jerga de un subcampo («Task LoRAs», «the LoRA» como nombre de un modelo) no es un término, y se reemplaza por lo que la cosa es o hace («fine-tuned model»). Después de cada edición se cuenta con `scripts/control_tex.py`. Si el glosario cambia, las figuras se regeneran con los términos nuevos.
5. **Si un término choca con el vocabulario congelado del diseño,** se elige el término del artículo, se mantienen los nombres preregistrados y se le avisa a Gabriel, porque cambiar lo congelado es decisión suya.

## Resumen

Indicación de Gabriel del 26 de octubre. La primera frase es una introducción liviana al problema, y lo que hicimos va en la segunda o la tercera. Los tres artículos de ICASSP abren igual, nunca con «We…».

1. **Contexto o necesidad,** liviano y específico. «Una frase que no podría encabezar otro artículo (filtro de Lipton).» [REFUTADO 2026-10-29 por Gabriel, que rechazó la apertura con un resultado y una cifra que ese filtro produjo en el v6 de la prueba, y por 49 resúmenes de ICASSP, donde casi todas las primeras oraciones podrían abrir otro artículo del mismo tema y ninguna abre con un resultado. Lo específico es nombrar la tarea con su término y afirmar algo preciso sobre ella (`genero_icassp.md`).] Puede ser la promesa del objeto o la necesidad que hay que cumplir.
2. **Hueco,** con «However» o una pregunta abierta con sus dos ramas («Whether X, or only Y, is unclear»).
3. **Qué se hizo,** con el objeto glosado y las condiciones.
4. **Resultados,** en palabras comunes, recorriendo las partes en orden, cada uno con su causa en la misma frase si la frase siguiente depende de ella.
5. **Conclusión,** concreta y transferible.

Indicaciones de Gabriel del 27 de octubre. Por qué. Gabriel no entendía «Task LoRAs», se perdía con un nombre de modelo sin glosa y con «pre-registered calibration», y el tramo central solo se entendía después de leer el artículo entero.

6. **El resumen es autocontenido, siempre.** Un lector que no leyó nada más lo entiende entero. No usa términos que solo define el cuerpo. Dice qué hace cada cosa con términos que cualquier investigador del área conoce («re-estimating the threshold on unlabelled clips»), sin bajar al lenguaje de la calle («El registro»).
7. **Cada objeto se nombra con lo que es y por qué se eligió.** «Qwen2-Audio, a widely used open model», no el nombre suelto. Una técnica se nombra por lo que hace («fine-tuning with low-rank adaptation (LoRA)»), no por una etiqueta de la jerga.
8. **Ningún número va solo.** Cada cifra dice qué compara y qué significa para el lector («85%, the fine-tuned model's balanced accuracy on clean clips», «50%, chance level»). Una diferencia con intervalo y sin referente no le dice nada. Una sola cifra bien leída vale más que cuatro sueltas.
9. **La conclusión es una instrucción que otro investigador puede seguir,** con su momento y sus pasos («Before crediting fine-tuning, recalibrate both models and compare how well each ranks clips»). Un lema amplio («Audits should calibrate both models alike») no se puede aplicar.
10. Se cuentan las palabras contra el límite del lugar con `scripts/control_tex.py`. Si el lugar limita el resumen por altura y no por palabras (la plantilla de ICASSP), el control se hace en el PDF y el tope en palabras que resulte se anota en la ficha. El resumen del v7 de ERC-LM tenía 150 palabras.
11. **Si el rigor alarga el resumen más allá del tope,** se recortan cifras y cláusulas secundarias, nunca exactitud. Queda un hallazgo por oración y una cifra por hallazgo. En el v3 de la prueba, hacer exacta cada oración llevó el resumen de 176 a 197 palabras.

Indicaciones del 3 de noviembre de 2026, con el v18 de ERC-LM (`ejemplo_erclm_v17_v18.md`). Por qué. El resumen del v17 era correcto y aun así un lector en frío salía de él con una conclusión que el artículo rechaza.

12. **Si el título es una pregunta, el resumen la responde,** con la misma fuerza que la conclusión. En el v17 la respuesta estaba solo en la conclusión, y el lector del resumen la dedujo de un «Yet» y la exageró.
13. **La cifra lleva el referente que la vuelve útil,** de dónde a dónde y frente a lo que el lector compara. «recovers about 30 balanced-accuracy points» pasó a «lifts balanced accuracy from 50 to about 80%, most of the way to the fine-tuned model».
14. **La recomendación, aplicada al caso del propio artículo, lleva a su conclusión.** Si falta el paso que la sostiene, se suma, o la recomendación promete menos. En el v17, comparar el ordenamiento y calibrar igual le daba el crédito al ajuste fino, y lo que lo cuestionaba era la sonda.
15. **Una palabra que el área lee de otro modo se cambia por la operación.** «calibrate» se leyó como calibración de probabilidades cuando se reestimaba un umbral. La supervisión de un análisis exploratorio se nombra («cross-validated on the test conditions»), para que el lector no suponga una fuga de datos.

## Título

El título es corto y directo, de unas diez palabras, porque Gabriel lo pidió así el 29 de octubre y la mediana de 49 títulos de ICASSP es 11. Dice el objeto y lo que se encontró o se pregunta. «El título nombra la pregunta o las partes, para que el lector sepa qué se mide antes de leer el resumen.» [Matizado el 29 de octubre. Nombrar las tres partes alargó el título de la prueba a 18 palabras. Las partes pueden quedar para el resumen.] El de ERC-LM fue «Criterion, readout or representation? Auditing speech detection in an audio-language model as acoustic evidence weakens», que nombra las tres partes, el objeto y la condición. Se escribe al final, junto con el resumen, y se revisa con el glosario.

## Introducción

Indicación de Gabriel del 26 de octubre. La introducción no contiene el trabajo relacionado, porque para eso está la sección que la sigue, y termina con las preguntas de investigación. No contener el trabajo relacionado no quiere decir no citar. El v7 de ERC-LM cita en su introducción los trabajos que sitúan el área y el que plantea el problema. Las seis versiones de la prueba no citaban a nadie ahí, y los jueces las tomaron por eso como textos de alguien sin experiencia (29 de octubre, `jurado.md`). Lo que se encontró va en el resumen, los resultados y la conclusión, no en la introducción.

El plan que funcionó en el v7 de ERC-LM, con el texto en el ejemplo trabajado.

1. **El problema y la pregunta abierta.** Qué es el objeto y por qué la tarea es una buena prueba. La observación que plantea el problema, contada por lo que hace el sistema («answers 'no speech' to more than 99% of the speech clips») y no por una métrica. La pregunta abierta con sus dos ramas, y qué tendría que hacer distinto un investigador según cuál sea cierta. Si el problema viene de un trabajo citado, se cuenta como lo que ese trabajo informó y la premisa se muestra con datos propios.
2. **Las partes, derivadas del mecanismo.** El párrafo abre con su afirmación («A detection by an ALM passes through three steps, and fine-tuning can change any of them»). Cada parte en el orden en que ocurre, definida por lo que entra y lo que sale, con el término marcado al definirlo. Después la huella que deja un error en cada una. Al final, cuál de ellas importa más y por qué.
3. **Cómo se ubica la respuesta.** El abordaje en una o dos frases, con el porqué del control decisivo («The fine-tuned model receives the same change, because…»).
4. **Las preguntas, una por parte, con rótulo en negrita.** Cada una dice qué se cambia, en qué condiciones, con qué se compara y, si es de sí o no, nombra las dos ramas.

Indicación de Gabriel del 3 de noviembre de 2026. En el v10 de ERC-LM el párrafo de las partes definía además el puntaje, el umbral de cero y la huella de cada error en BA y AUROC, y las preguntas tenían dos o tres subpreguntas cada una. La introducción quedó densa, más allá de lo que hace una introducción. La introducción nombra las partes y dice por qué importa distinguirlas. Las definiciones formales y las huellas en las métricas van a la apertura del método, y cada pregunta es una.

Indicaciones de Gabriel del 27 de octubre. Por qué. Las cifras del primer párrafo no le decían nada al lector («Genial, ¿y?»), un párrafo abría con «What changed matters because…», la definición de las partes era pobre por querer resumir demasiado y las preguntas no se explicaban.

- **El problema se cuenta en términos que el lector pueda transferir** a su propio trabajo.
- **Cada párrafo abre con su afirmación,** no con una muletilla de transición.
- **Rigor terminológico antes que brevedad** (sección «Prosa»).
- **Cada pregunta de investigación se explica.** Una pregunta de una línea con términos sin definir («Is the LoRA's own criterion well placed?») no alcanza.

Comentarios de Arshdeep Singh, coautor, sobre el v18 de ERC-LM, 10 de noviembre de 2026. El título preguntaba si el ajuste fino hace oír mejor, y su primera marca fue «why we need to fine-tune the ALMs?». Si el artículo examina una práctica, la introducción la presenta antes de cuestionarla, con dónde se usa, qué gana y qué cuesta, con citas. Sin eso, la pregunta del título no tiene suelo para quien no comparte el proyecto. En el esquema esa práctica tiene su propia oración. La literatura que el artículo ya tenía sobre ella servía de apoyo en resultados y se fue con un recorte, así que nadie notó que faltaba en la introducción. Otras once de sus doce marcas en la página 1 preguntaban por el referente de una palabra («hear», «gain», «evidence», «ranking», «re-estimating it», «accuracy of what?»). Cada término de las aperturas se define donde aparece, con lo que significa en este artículo, incluso cuando el título lo usa como metáfora. El v19 lo resolvió con un párrafo para la práctica y otro que define oír más antes de usarlo (`docs/COMENTARIOS_AS_v18.md` de ERC-LM).

## Trabajo relacionado

Indicación de Gabriel del 26 de octubre. Va en una sección propia, inmediatamente después de la introducción, ordenada por parte con el rótulo de su pregunta en negrita («**Criterion (RQ1).**»).

Indicación del 27 de octubre. El lector tiene que poder conectar lo que queremos estudiar con lo que ya se hizo sin hacer el trabajo él mismo. Por qué. La sección del v6 enumeraba hallazgos sin esa conexión. Cada párrafo sigue este orden.

1. El problema que estudiaron los antecedentes, en palabras del lector.
2. Qué hizo o qué encontró cada trabajo, con su alcance.
3. Qué tomamos de él y por qué, o en qué se queda corto para nuestra pregunta.
4. Qué sugieren para nuestra pregunta, con su rótulo («Fine-tuning could likewise act mainly on its criterion, which RQ1 tests»).

Los trabajos más cercanos van en la parte que más tocan, y la sección termina en lo que ninguno hace y nuestro diseño sí, adelantándose a la objeción obvia. No es una lista de citas. Tampoco describe cómo funcionan los sistemas que se evalúan, porque eso va en el método. En la prueba desde cero, el párrafo de RQ1 era un catálogo de detectores y no decía qué se sabía antes sobre la pregunta.

## Método

Indicación de Gabriel del 27 de octubre. **El método empieza por el abordaje, motivado desde las preguntas.** Antes de los datos y el modelo va una subsección que dice qué exige cada pregunta y qué decisión de diseño sale de eso, cada una abierta por su necesidad («To see where each step fails, …», «Because a criterion error lowers accuracy but not ranking, …»). El lector viene de un problema y de unos antecedentes, y si el texto cae en «nosotros hicimos esto» no entiende por qué. Por qué. El v6 empezaba directamente con cómo se generaron los datos.

- Después lo común (datos, modelo), cada elemento con su porqué.
- Después las pruebas y las hipótesis, un párrafo o una frase por parte, en el orden de las partes y cada hipótesis con la pregunta que contesta. Si falta espacio, pruebas e hipótesis van juntas.
- Cada símbolo se define en la frase que sigue a la ecuación. La notación compartida se declara una vez, antes de usarla.
- Se dice qué comparten la propuesta y la comparación, para aislar la diferencia. Lo nuevo se separa de lo previo con una frase explícita.
- Lo que se fijó antes de ver los datos se dice, y lo exploratorio se rotula como tal. Si todo es exploratorio, el abordaje lo dice en una frase, y cada elección ajustada con los mismos datos que se informan (un umbral, un subconjunto, una métrica) va con una versión que no la ajusta sobre esos datos, por ejemplo un umbral elegido en otras sesiones, y con intervalos que repiten la elección en cada réplica. El mejor umbral elegido sobre los datos de prueba es un techo, no un resultado.
- Lo exploratorio que nació de un resultado no va acá sino en resultados.

Indicación de Gabriel del 3 de noviembre de 2026. **Cada decisión de método sale de la pregunta, por un requisito.** La cadena se lee en el texto. La pregunta pide algo (ver dónde falla cada paso, comparar con la misma supervisión, que la clase no se lea del corpus), y ese requisito justifica la decisión. «Seguimos el diseño del estudio anterior» justifica solo lo heredado, y aun así se dice por qué heredarlo sirve a la pregunta. El porqué de cada decisión sale de los documentos de diseño del proyecto, nunca se inventa después, y una decisión sin motivo escrito se presenta como dato y no como elección justificada. **Dentro de cada subsección, las decisiones se agrupan bajo subtítulos en línea**, cortos y en negrita al comienzo del párrafo, en la misma línea que el texto («**Data.** We rebuild…», «**Model.** We use…»), para que el lector sepa qué grupo lee sin gastar una línea por subtítulo. Por qué. El método del v11 de ERC-LM listaba decisiones en bloques largos bajo cada subtítulo, difíciles de seguir, y no justificaba casi ninguna. El recorte del v11 conservó las decisiones y perdió sus motivos, porque el registro de afirmaciones controlaba los resultados y no las decisiones de diseño.

## Resultados

Indicación de Gabriel del 27 de octubre. **Los resultados cuentan una historia.** Por qué. Los del v6 se leían como un problema de estadística, categorías con nombre (H1, AUROC) y números, sin que se entendiera cómo cada valor permitía concluir algo sobre las preguntas y sobre cómo funciona el sistema.

- Una subsección por parte, con el nombre de la parte y el rótulo de su pregunta como encabezado («Criterion (RQ1)»).
- Cada subsección sigue el razonamiento. Qué esperaríamos ver si una explicación fuera cierta, qué vimos, qué explicación cae, qué intervención lo confirma y qué queda abierto, que es la bisagra hacia lo siguiente («Why is the threshold so far off?»).
- Cada número entra porque mueve el argumento, y la frase dice qué significa («its BA stays at 50.1 to 50.3%, chance level»). Los números que no mueven el argumento salen del cuerpo. El texto no repite los valores de la tabla, salvo el que su frase necesita, y un párrafo no encadena cifras hasta que el lector pierde qué afirma.
- Antes de interpretar una cifra se la compara con la regla trivial y con el azar, y la frase dice cuál es su referente. Una métrica que la regla trivial alcanza (F1 cuando casi todo es positivo) se reemplaza o se acompaña por una que no (BA, AUROC).
- El rótulo de una hipótesis acompaña al resultado, no lo reemplaza. Primero va qué se encontró en palabras y después el rótulo y el intervalo («(H1, +31.0 [29.3, 32.5] points)»).
- Lo inesperado lleva su conjetura rotulada como tal, y el límite va en la frase del resultado que limita.
- Si un resultado de una parte depende de otra, se dice con una bisagra y una glosa («where that decision fails (Sec. 4.1)»).
- Cada subsección cierra con la respuesta a su pregunta en una frase («So, for RQ1, …») y con lo que esa respuesta dice sobre cómo funciona el sistema.
- **Tablas y figuras.** Antes de cada una, cómo leerla. Su título dice la conclusión y se entiende sin el texto. La leyenda define cada término que usa, porque LaTeX puede imprimir el flotante antes del párrafo que lo presenta. En el `.tex` el flotante va después de ese párrafo.
- **Qué merece una figura.** En las cuatro páginas del v7 de ERC-LM entraron una tabla y una figura. La figura muestra el giro del argumento, lo que una media esconde (en ERC-LM, el cruce por duración que explicaba un empate). La tabla junta los números que el texto compara. Antes de dibujar se carga la skill `dataviz`, y cada serie se distingue también por la forma del marcador, para la impresión en gris.

## Conclusión

Una sola sección final, en tres párrafos, como en el v7 de ERC-LM.

1. Una respuesta por pregunta, en orden y con su rótulo, en dos o tres frases.
2. Un control concreto por respuesta, para quien trabaja con sistemas parecidos, en imperativo y con su momento y su porqué («Compare BA with AUROC in each condition before fine-tuning, since…»). Cada control le dice al experto algo que no sabía. Elegir umbrales en datos separados o revisar que el pipeline no aplique dos veces una sigmoide no son lecciones del artículo, son prácticas de manual. Si una respuesta no deja un control así, la conclusión trae menos controles.
3. Los límites que no se dijeron donde aplicaban.

Indicaciones del 3 de noviembre de 2026, con el v18 de ERC-LM. La respuesta a cada pregunta no achica ni agranda lo encontrado. «near-chance detection of short and noisy speech» sugería que el modelo fallaba en lo degradado, y fallaba en todas las condiciones. Cada pregunta deja su control, y el que va antes de la afirmación que el artículo cuestiona no puede faltar. Un control que repite la definición de una métrica («A gap that remains with the best threshold of each condition is one of ranking») no le enseña nada al experto y sale. La condición de la que depende un control (un lote balanceado) va con el control, porque quien se lleva la receta no lee el método. El epígrafe de una tabla define cada rótulo de sus filas, porque el lector apurado mira la tabla sin el método.

Si el lugar y el espacio lo permiten, los controles pueden ir en su propia sección antes de la conclusión, con el mismo orden.

## Apéndice

Si hay material suplementario, abre con una sección de resultados adicionales ordenada por las mismas partes («Further results for the three questions»), donde queda todo lo que salió del cuerpo, con el lugar del cuerpo al que pertenece. El cuerpo no remite a él. Las referencias que solo cita el apéndice pueden quedar después del límite.

## Ajustar al límite de páginas

Antes de recortar frases se decide qué dice el artículo, una o como mucho dos cosas, y se sacan los experimentos que no las sostienen, aunque sean buenos (indicación de Gabriel del 3 de noviembre de 2026). El v10 de ERC-LM sostenía once resultados en cuatro páginas. Cada vuelta los conservó todos y sacó explicaciones, y el texto quedó comprimido e ilegible aunque cada oración fuera correcta (`docs/PROPUESTA_recorte_v11.md` de erclm-2027).

Un borrador que explica más ocupa más. En el v7 de ERC-LM el primer borrador se pasó unas 35 líneas. Se recorta en este orden.

1. Los números que no mueven el argumento, al apéndice, y el texto dice en palabras qué se encontró.
2. Las ramas laterales, al apéndice o a una cláusula de los límites.
3. Las repeticiones que encuentra la lectura de control, por ejemplo una idea dicha en el abordaje y repetida en las pruebas.
4. Subsecciones que se pueden unir, porque cada encabezado ocupa renglones.
5. El tamaño de las figuras.
6. Las frases, con la prueba de borrar cada palabra.

Antes que todo eso van las líneas cortas, porque no cuestan contenido. `scripts/lineas_cortas.py` lista los renglones del cuerpo con pocos caracteres, casi siempre la última línea de un párrafo («rion.», «more.») o la que queda antes de una ecuación («when»). Se reescribe el párrafo para que esa palabra suba a la línea anterior y cada una gana un renglón. La reescritura cambia una palabra por otra más precisa o saca una que sobra, y se lee de corrido como la anterior. Si la única forma es sacar una premisa o un referente, la línea se queda (indicación de Gabriel del 3 de noviembre de 2026, con el v18 de ERC-LM).

No se recortan las definiciones, la explicación de las preguntas, las causas de los resultados ni las bisagras. No se tocan márgenes, fuentes ni espacios del formato del lugar. Si después de todo no entra, se le pregunta a Gabriel qué sale.

## Cómo estudiar artículos de ejemplo

Indicación de Gabriel del 26 de octubre. Para aprender a redactar para un lugar se leen artículos viejos de ese lugar con muchas citas, como los leería un humano.

1. Se eligen tres o cuatro, de géneros distintos (método, estudio comparativo, sistema), con citas verificadas (OpenAlex).
2. El texto se guarda en un archivo sin mirarlo (`pdftotext`, o la versión HTML de ar5iv si el orden de las columnas se pierde).
3. Se lee de a uno o dos párrafos. Después de cada tramo se anota qué concepto aparece, cómo se presenta, si ya estaba presentado y qué imagen del problema queda.
4. Al final se arma el mapa de cómo se introdujeron los conceptos hasta la imagen completa, y se cuentan las vueltas atrás.
5. Las notas van a `docs/LECTURAS_<lugar>.md` y lo aprendido a esta skill, decidiendo qué queda y qué sale. Para ICASSP ya está hecho en `referencias/lecturas_icassp.md`.

## Qué hacen los artículos de ICASSP que se leen sin volver atrás

Aprendido de Graves y otros 2013, Hershey y otros 2017 y Chen, Parada y Heigold 2014. Vale como punto de partida para otros lugares hasta que se estudien los suyos.

1. **El concepto llega cuando el lector ya necesita el nombre.** Chen describe la necesidad (manos libres, poca memoria, baja latencia) antes de decir «keyword spotting». Graves presenta cada arquitectura por el defecto que resuelve.
2. **Lo nuevo se arma con piezas ya presentadas.** La RNN profunda de Graves es profundidad más contexto largo, dos cosas que el lector ya tiene.
3. **Cada reaparición trae su glosa.** Una cláusula recuerda qué hace el concepto. No se confía en que el lector recuerde una sigla de otra sección.
4. **Una vara única ordena todo.** Chen evalúa cada antecedente y cada ventaja con los requisitos de su segundo párrafo. Hershey ordena el artículo por sus tres preguntas.
5. **Pocos nombres, que se lean solos, declarados al aparecer.** «Deep KWS», «referred to as VS data», «henceforth 70M».
6. **Antes del número, cómo leerlo.** Hershey explica por qué su mAP es bajo antes de mostrarlo.
7. **Pregunta, dato y respuesta.** Cada experimento abre con su pregunta, muestra el dato y cierra con la respuesta, con la fuerza justa («weak support», «we conjecture»).
8. **El límite va donde aplica,** en la frase del resultado que limita, no solo en una sección final.
9. **Lo abstracto baja enseguida a un ejemplo concreto.** «okay google» con tres etiquetas, clases como «Boeing 757».
10. **El cierre vuelve a la pregunta o a los requisitos del principio,** en dos o tres frases.

## Lectura incremental de control

Antes de dar un borrador por terminado se lee el PDF como lo leería un humano, de a un párrafo y sin mirar lo que sigue, y se lleva un registro. Las tablas y figuras se leen donde LaTeX las imprime, no donde están en el `.tex`.

1. Para cada párrafo se anotan los conceptos, siglas, símbolos y números que **presenta**, los que **usa**, y para cada uso si ya se presentó y cuántos párrafos atrás.
2. Se marca como **vuelta atrás**
   - un uso antes de la presentación, también en una tabla o figura impresa antes del párrafo que la presenta,
   - un uso sin glosa de algo presentado en otra sección o más de tres párrafos atrás,
   - una sigla o un símbolo que se presenta y casi no se usa,
   - un número de comparación que el lector tiene que recordar de otra tabla o sección,
   - un párrafo que no deja claro qué pregunta responde.
3. Se marca como **salto**
   - una afirmación que se apoya en algo que todavía no se dijo,
   - un concepto que aparece sin el problema o la pregunta que lo justifica,
   - un cambio de foco sin la frase que dice qué resultado lo provoca,
   - un paso del argumento que solo está en el apéndice,
   - una cita usada como insumo sin decir qué hizo o qué encontró el trabajo citado, o un resultado ajeno presentado como hecho general.
4. Se marca como **desorden** una parte que aparece fuera de su orden, una sección que trata dos partes sin decirlo, un concepto con más de un término y una idea dicha dos veces.
5. Se marca como **registro**, leyendo como un revisor del área, cada oración que explica algo que ese revisor sabe, dice una verdad obvia, usa una palabra de la calle donde hay un término técnico o un adjetivo donde hay un número, lleva una etiqueta de fuerza o repite una oración del ejemplo («El registro»). Se marca como **literal** cada oración que, tomada al pie de la letra, es falsa, vacía, tautológica, ambigua o se apoya en algo no presentado («Cada oración se toma en serio»).
6. Al final de cada sección se escribe en una frase la imagen del problema que tiene el lector hasta ahí. Si no sale, la sección no armó la imagen.
7. Cada marca se corrige en el lugar. Una vuelta atrás con una glosa, moviendo la presentación antes del uso o sacando la sigla. Un salto con la derivación, el porqué o la bisagra que falta. Un desorden reordenando, unificando el término o borrando la repetición. Una marca de registro borrando la explicación o la verdad obvia, o poniendo el término, el número o el verbo que corresponde.

## Errores que ya pasaron

Cada uno costó una vuelta y tiene su control.

- **Un flotante impreso antes de su definición.** La tabla y la figura del v7 salían arriba de la página, antes del párrafo que definía lo que mostraban. Se controla en la lectura del PDF y la leyenda define sus términos.
- **Un término prohibido que vuelve.** «unadapted» quedó en el v7 aunque el glosario lo prohibía. Se controla con `scripts/control_tex.py` después de cada edición.
- **Un resumen de cuatro cifras sin referente** y **una definición recortada hasta no decir nada** (v6). Se controla con las reglas del resumen y la de rigor antes que brevedad.
- **Una versión nueva que no se compila ni se descarga.** El v7 no estaba en la lista de archivos del workflow. Al crear la versión se suma a la compilación.
- **Las barras invertidas que se pierden** al escribir LaTeX con heredocs del shell. En la prueba desde cero pasó también con `sed` (`\ref` quedó como `ef`) y con cadenas comunes de Python. Se escribe con la herramienta de archivos o con cadenas crudas.
- **Un hallazgo que era la regla trivial** (prueba desde cero). El mejor F1 de cinco detectores era el de responder siempre «speech». Se controla con «Del material al argumento», punto 2.
- **Un preámbulo que no compila sin el kit del lugar** (prueba desde cero). `\usepackage{spconf}` sin `spconf.sty` corta la compilación. El esqueleto de `plantillas/` cae a una aproximación cuando falta.
- **Un borrador que suena ingenuo** (prueba desde cero). Seguía las reglas de estructura, pero le explicaba al lector lo que sabe y copiaba oraciones del ejemplo. Gabriel dijo que sonaba «a tonto». Se controla con «El registro» y con la marca de registro de la lectura de control.
- **Entregar sin leer** (prueba desde cero, 27 y 28 de octubre). El v1 y el v2 se le pasaron a Gabriel habiendo mirado una o dos páginas, confiando en un contador y en el informe del mismo modelo. Se controla con «Antes de entregar» de `SKILL.md`.
- **Oraciones que cumplen reglas y no dicen nada verdadero** (v2 de la prueba). El registro había mejorado y los contadores daban cero, pero el comienzo, leído al pie de la letra, provocaba «what is this?». Mi propia revisión del v2 se fue al contenido, que en la prueba está fijo, y no lo vio. Se controla con «Cada oración se toma en serio».
- **Reglas que existían y no se cumplieron** (primer borrador del v3 de la prueba). El título seguía imitando al de ERC-LM y el trabajo relacionado seguía siendo un catálogo de detectores, aunque la skill prohibía las dos cosas. Una oración no era gramatical, el resumen creció 21 palabras y un control de la conclusión era una práctica de manual. Lo encontró la revisión del paso 8 y se corrigió antes de entregar. Por eso la revisión propia no se saltea aunque la sesión que escribió diga que cumplió todo.
- **Un control de prosa a mano que se saltea líneas** (prueba desde cero). Un `grep` que filtraba las líneas con `\cite` no vio unos dos puntos. Se controla con `scripts/control_tex.py --prosa`.
- **Un artículo propio sin aceptar usado como premisa** (v6). Se controla con «Las citas no le enseñan nada al lector».

## Qué se descartó y por qué

- **Encabezados de resultados afirmativos.** Ninguno de los tres artículos de ICASSP los usa y ocupan renglones en dos columnas. Los encabezados son los nombres de las partes.
- **Lista de aportes con viñetas.** Ninguno de los tres la usa. Las preguntas y las respuestas van en prosa.
- **La fórmula de Farquhar** (abrir el resumen con el aporte). Los tres abren con contexto, y Gabriel lo pidió así.
