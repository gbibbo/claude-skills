---
name: redactar-articulo
description: Plan iterativo para escribir o corregir un artículo científico con Gabriel Bibbó, de cualquier tema y lugar de publicación. El agente arma la historia y el esquema, escribe, compila y lee su propio PDF de a un párrafo como un lector que no conoce el trabajo, anota dónde ese lector se pierde, reflexiona sobre por qué y reescribe, en varias pasadas con una pregunta distinta cada una, hasta que una lectura completa no encuentra nada. Cargar antes de escribir o reescribir cualquier parte del artículo, al recibir comentarios de coautores o revisores (también anotaciones en un PDF) y antes de entregar un PDF. Lo aprendido y las indicaciones de Gabriel están en referencias, para consultar al reflexionar sobre un problema concreto.
---

# Redactar un artículo

Creada el 26 de octubre de 2026 con el artículo de ERC-LM (workshop de ICASSP 2027) y rehecha el 28 de octubre. Hasta ese día era una lista de reglas, y los borradores que una sesión escribió desde cero con ella cumplían las reglas y aun así eran poco claros y poco lineales. Gabriel señaló que lo que produjo el v7 de ERC-LM no fueron reglas sino un plan iterativo, en el que el agente leía su propia redacción y reflexionaba sobre ella, y pidió que la skill replique eso. El 29 de octubre, después de rechazar seis versiones de la prueba, Gabriel pidió mecanismos robustos para saber si un resultado tiene calidad académica. La skill sumó el género del lugar, leído en artículos publicados antes de escribir, y un jurado ciego que compara el texto con ellos antes de entregar. Con esta versión, más la pasada de aperturas y títulos, un escritor sin contexto escribió el v8 de la prueba, y Gabriel lo aprobó el mismo día. Es la versión aprobada, con la etiqueta `redactar-articulo-aprobada-2026-10-29` en `gbibbo/claude-skills` (`referencias/ejemplo_prueba_v7_v8.md`).

**Gabriel tiene experiencia redactando artículos y sus indicaciones mandan** sobre las guías externas, las skills de terceros y los hábitos del modelo. Cada indicación nueva suya se asienta en el mismo turno en `referencias/indicaciones_gabriel.md`, con fecha y porqué, y si cambia cómo se trabaja, también en este plan. La copia canónica está en el repo privado `gbibbo/claude-skills`, carpeta `redactar-articulo`. Si esta copia vive dentro de un proyecto, el cambio se hace en las dos en el mismo turno.

## La idea

Un artículo claro no sale de cumplir reglas. Sale de escribir, leer lo escrito como lo leería otro, darse cuenta de dónde ese lector se pierde, entender por qué y reescribir, varias veces. Así se hizo el artículo de ERC-LM del v5 al v7 (`referencias/proceso_erclm.md`).
- Cada vuelta tuvo una sola pregunta, y el PDF se leyó entero con esa pregunta.
- Cada problema se pensó hasta su causa antes de tocarlo.
- Muchas secciones se rehicieron desde el esquema en lugar de parchearse.
- Entre vuelta y vuelta, Gabriel leía y marcaba lo que el agente no había visto.

Un humano lee de a un párrafo y solo sabe lo que ya leyó. Un modelo ve el texto entero de golpe y no nota lo que a un humano le falta. Por eso cada lectura se hace de a un párrafo, sin mirar lo que sigue, y se escribe qué entiende el lector en cada punto. El texto no fue claro si en algún momento el lector tiene que volver atrás, no entiende por qué se afirma algo o no se lo cree.

Quien escribe no puede juzgar solo si su texto suena a un artículo del lugar. El v5 y el v6 de la prueba desde cero pasaron todas las pasadas y la lectura de quien entregaba, y Gabriel los rechazó. Por eso hay dos anclas fuera de quien escribe. Antes de escribir, artículos publicados del lugar muestran cómo se escribe ahí (paso 3 de «Antes de escribir»). Antes de entregar, un jurado que no sabe cuál es cuál compara el texto con otros publicados (sección 4).

`referencias/lo_aprendido.md` junta lo que dejaron esas reflexiones, por ejemplo cómo se arma un resumen, qué hacer con las citas, el registro, las partes o cada oración en serio. Sirve para entender un problema que una lectura ya encontró. No se escribe con esa lista al lado ni se la usa para controlar si se cumplió. Una pasada que solo controla reglas no es una lectura.

## 1. Antes de escribir

1. **La ficha.** Lo propio del artículo va en `docs/FICHA_articulo.md` (`plantillas/FICHA.md`). Ahí van estas cosas.
   - el lugar y sus límites
   - las partes y el glosario
   - lo congelado
   - cómo se compila y dónde se deja el PDF para Gabriel.

   Si Gabriel no está, cada duda va a `docs/PREGUNTAS.md` con el valor elegido mientras tanto, y se sigue.
2. **Entender el material.** Hay que saber de dónde sale cada cifra y qué dice de verdad. Eso se logra recalculándola y comparándola con la respuesta trivial. Las dudas sobre el contenido se le dicen a Gabriel aparte. La skill se ocupa de la prosa y no cambia el contenido (`lo_aprendido.md`, «Del material al argumento»).
3. **El género del lugar.** Antes de escribir se mira cómo escribe el lugar.
   - `scripts/corpus_arxiv.py` baja de arXiv el resumen y la introducción de unos 50 artículos aceptados del lugar sobre temas vecinos, elegidos al azar.
   - Se parten en dos mitades. Una sirve para aprender el género. La otra es del jurado y no se lee, para no escribir parecido a los textos contra los que se compara.
   - Se leen los resúmenes y las introducciones de la primera mitad y se escribe `docs/GENERO.md` (`plantillas/GENERO.md`). Ahí van cómo abren el resumen y la introducción, en qué oración entra lo que hace el artículo, cuántas cifras lleva un resumen, cuánto cita la introducción y cómo termina, con oraciones reales citadas.

   Para ICASSP ya está en `referencias/genero_icassp.md`. Si el artículo se aparta del género por una indicación de Gabriel, se anota con su razón. Por qué. Hasta el 28 de octubre quien escribía no veía ningún artículo real del lugar. Los borradores de la prueba abrían con cifras, ponían una en la mitad de sus oraciones y no citaban a nadie en la introducción. En 49 resúmenes de ICASSP la mediana es una cifra por resumen, ninguno abre con un resultado, y las introducciones citan desde la primera oración.
4. **La historia en cinco oraciones.** Se escribe sin mirar nada.
   1. El problema.
   2. Por qué le importa a un colega del área.
   3. Qué se hizo.
   4. Qué se encontró.
   5. Qué cambia para quien lo lea.

   Después se lee como la leería ese colega. ¿Entiende el problema? ¿Le importa? ¿La última oración le dice algo que no sabía? Si la historia no sale o no convence, todavía no se sabe qué se quiere decir, y escribir el artículo no lo va a resolver. Se piensa más o se le pregunta a Gabriel.
5. **El esquema.** Va una oración por párrafo, con qué afirma y por qué viene después del anterior (`plantillas/ESQUEMA.md`). Las partes salen de esta historia, no de otro artículo. Se lee el esquema solo, de corrido, como una versión corta del artículo, y se le hacen estas preguntas.
   - ¿Es una línea?
   - ¿Cada párrafo sale del anterior?
   - ¿Hay algo que el lector necesita y todavía no tiene?

   Se corrige hasta que se lea como una línea. Corregir el esquema cuesta mucho menos que corregir el texto.
6. **El vocabulario del área.** La historia se escribe en palabras comunes para probar la idea, pero el artículo no hereda ese registro. Para cada concepto se busca el término que usa la literatura del área, el de los trabajos que se citan y el de los artículos del corpus del género, y se lo anota en el glosario del esquema. Las partes se nombran también así. Un término establecido del área no es jerga. Jerga es la etiqueta que inventa una comunidad chica o un solo trabajo, como «Task LoRAs». El v7 de ERC-LM tomó «criterion» de la teoría de detección de señales. En el v4 de la prueba, en cambio, las partes se llamaron «threshold» y «TV speech» para que se entendieran sin definirse, y Gabriel juzgó que el lenguaje no era suficientemente científico.

## 2. El primer borrador

Se escribe todo siguiendo el esquema, sin pulir.
1. Primero la figura y la tabla, que anclan los resultados.
2. Después los resultados y el método.
3. Después la introducción y el trabajo relacionado.
4. Al final el resumen y el título.

El resumen y la introducción se escriben con `docs/GENERO.md` al lado. Cada oración del resumen hace lo que hace la oración que ocupa ese lugar en los publicados, y la introducción abre como abren ellos, con las citas de los trabajos que sitúan el área. Se toma la forma y nunca las palabras.

Se compila, con `plantillas/paper.yml` si no hay LaTeX local, y se lee en PDF, nunca en el `.tex`. Los cambios al `.tex` se hacen con la herramienta de archivos o con un script de Python guardado en un archivo, nunca con comandos del shell, que se comen las barras invertidas.

## 3. Las pasadas

Cada pasada tiene una pregunta y siempre el mismo ciclo.

1. **Leer.** Se lee el PDF entero, de a un párrafo, como un lector del área que no conoce este trabajo, sin mirar lo que sigue.
2. **Anotar mientras se lee.** Va en `docs/LECTURA_v<N>.md`.
   - Después de cada párrafo, qué sabe el lector ahora y qué espera que venga.
   - Dónde tuvo que volver atrás, qué no entendió y qué no se creyó.
   - Al final de cada sección, la imagen del problema que tiene el lector, en una oración. Si no sale, la sección no la armó.
3. **Reflexionar antes de tocar el texto.** Para cada problema anotado se escribe, junto a la anotación, por qué pasó. Estas son causas frecuentes.
   - el concepto llega antes de que el lector lo necesite
   - el párrafo hace dos cosas
   - falta el paso que une dos afirmaciones
   - la oración dice algo falso o vacío
   - una palabra no tiene referente.

   Si varios problemas tienen la misma causa, se arregla la causa. Si la causa está en el orden de la sección, se vuelve al esquema y la sección se reescribe, sin parchearla. Para un problema que ya se vio antes, `lo_aprendido.md` ayuda a nombrarlo.
4. **Reescribir y compilar.** Cada enunciado que se reescribe, se expande o se acorta se coteja antes con el registro de afirmaciones del artículo (`docs/AFIRMACIONES_v<N>.md`). Ahí cada afirmación tiene las premisas que la sostienen, la fuente de cada número, el banco, las condiciones y la supervisión de cada lectura, si es confirmatoria o exploratoria, qué no permite concluir y cómo estaba escrita en las versiones anteriores. Las decisiones de método también entran al registro, cada una con el requisito de la pregunta que la justifica y el documento de diseño donde consta ese motivo. Una decisión sin motivo escrito no se justifica en el texto (indicación de Gabriel del 3 de noviembre de 2026). Las versiones anteriores sirven para recuperar premisas, y la evidencia decide si siguen valiendo, porque un número bien copiado puede acompañar una inferencia equivocada (revisión de la propuesta de recorte de ERC-LM que Gabriel pegó el mismo día). Si una premisa quedó fuera del texto, vuelve, o la afirmación se achica hasta lo que el texto sostiene. Por qué. El 3 de noviembre de 2026 Gabriel pidió que al reescribir el argumento siga fiel a lo medido, porque entre versiones de ERC-LM se habían perdido premisas que sostenían una afirmación.

Las preguntas van en este orden, y una pasada puede pedir que se repita otra anterior.

- **Las aperturas y el título.** Son lo primero que ve el lector y lo que Gabriel lee para juzgar el nivel del artículo, así que tienen su propia pasada, antes que el resto. Se escriben después de que la historia está clara, al lado de cinco aperturas reales de `docs/GENERO.md`.
  1. La primera oración del resumen sitúa a quien no conoce el trabajo. Nombra la tarea con su término, dice dónde importa y se entiende entera en una lectura. No abre con una pregunta indirecta ni con una subcuestión que da por sabido el problema.
  2. La segunda sigue contextualizando, con la dificultad o lo que falta dicho en general. Las cifras y los resultados de otros estudios, aunque sean la ocasión del artículo, van más abajo o en la introducción.
  3. La introducción empieza suave. El primer párrafo dice qué es la tarea, en qué sistemas importa y qué tiene de difícil el escenario, con citas generales, antes de lo técnico y de lo propio del artículo.
  4. El título es corto y directo. Dice el objeto y lo que se encontró o se pregunta en unas diez palabras, cuando la mediana de ICASSP es 11. Los encabezados de sección también son cortos y dicen de qué trata cada sección.
  5. Se prueban en frío antes del jurado. Un subagente que no conoce el trabajo lee solo el título y las dos primeras oraciones del resumen. Dice de qué trata el artículo y por qué importa, y qué palabra o qué relación no entendió. Si no puede decirlo, la apertura no sirve.
  6. La primera oración de la introducción no repite la del resumen, ni con otras palabras. Quien lee el artículo las lee una detrás de la otra, y la misma apertura dos veces se nota como relleno. Las dos sitúan, pero desde lugares distintos. El resumen sitúa en una oración lo que el artículo necesita, y la introducción abre más amplia o desde otro ángulo, por ejemplo por el área y los sistemas donde importa, con su cita, o por el escenario y su dificultad, y llega a la tarea en su propio orden. Antes de cerrar la pasada se ponen las dos aperturas una al lado de la otra. Por qué. El 3 de noviembre de 2026 Gabriel leyó el artículo de la prueba sobre `vad_benchmark` y encontró que el resumen y la introducción abrían con la misma oración («Off-the-shelf … can detect speech in domestic audio without …»), que no deben ser iguales. Los puntos 1 y 3 les daban a las dos la misma tarea y nada pedía que difirieran.

  Por qué. El v7 de la prueba pasó el jurado con un tono que Gabriel encontró mucho mejor, pero su resumen abría con una subcuestión que no se entendía entera, usaba la segunda oración para el resultado de otro estudio y la introducción empezaba de lleno. Su título tenía 18 palabras.
- **La línea.** ¿Cada párrafo sale del anterior y lleva al siguiente? ¿Hay un momento en que el lector no sabe por qué está leyendo eso, o en que algo se afirma antes de mostrarse?
- **Lo que el lector tiene.** ¿Se usa algo antes de que el lector lo tenga, sea un término, una sigla, una convención o una cita? ¿Se le explica algo que un lector del área ya sabe? ¿Un concepto tiene dos nombres, o un nombre nombra dos cosas?
- **Cada oración en serio.** Leída sola y al pie de la letra, ¿es verdad, le dice al experto algo que no sabía y se lee de corrido? Está desarrollada en `lo_aprendido.md`, «Cada oración se toma en serio».
- **Una idea, un lugar.** ¿Alguna idea está dicha en dos lugares? Se listan las ideas del texto con cada lugar donde aparecen, se elige el lugar donde mejor sirve al argumento, en general donde se demuestra o donde se usa por primera vez, y de los demás se borra. Una remisión breve («Sec. 2») no es repetición. Volver a explicar, volver a dar la cifra o volver a justificar sí lo es, también dentro de un mismo párrafo. El resumen y la conclusión resumen a propósito, pero no repiten las cifras ni las explicaciones del cuerpo, la introducción no repite oraciones del resumen, empezando por la primera, y las respuestas al final de cada sección no repiten las cifras del párrafo. Por qué. El 3 de noviembre de 2026 Gabriel pidió este control sobre el v9 de ERC-LM, que decía en la introducción y otra vez en el método que se cambia un paso por vez en los dos modelos, y que un criterio mal ubicado baja la exactitud sin tocar el ordenamiento.
- **Cada enunciado se explica a sí mismo.** Leído solo, ¿se entiende qué afirma y por qué es verdad, sin abrir la referencia ni ir a otra sección? La cita es la evidencia de que el enunciado es verdadero, no su argumento. Si el porqué está en la referencia, se escribe en la oración. Si una inferencia («so…», «therefore…») necesita una premisa que quedó en otro párrafo o en el apéndice, la premisa vuelve a la oración. Un término o un objeto se define antes de usarse, en el orden en que el lector lo encuentra. Ejemplo. «Speech detection in short clips is also a clean test…, unlike frame-level voice activity detection [2, 3]» no dice en qué se diferencia, y el lector tendría que abrir [2, 3] para saberlo. Por qué. Gabriel lo señaló en esa oración del v9 de ERC-LM el 3 de noviembre de 2026.
- **El lenguaje del área.** Antes de esta pasada se lee un texto de referencia escrito en el lenguaje del área, por ejemplo los fragmentos del v7 en `referencias/ejemplo_erclm_v6_v7.md` o un párrafo de un artículo muy citado del lugar. Recién después se vuelve al propio PDF. El texto de referencia natural es el corpus del género. Para cada oración del resumen y de la introducción, y para cada afirmación de los resultados y la conclusión, la pregunta es qué concepto técnico expresa y si lo dice con el término y el predicado que usaría ese texto. Un verbo de todos los días («say», «mix», «leave out», «beat», «carry», «fix», «measure apart») suele estar ocupando el lugar de uno preciso («is uninformative about», «conflates», «is threshold-independent», «exceeds», «isolate»). `referencias/ejemplo_lenguaje_cientifico.md` muestra oraciones del v4 de la prueba junto a cómo las escribiría el área.
- **El revisor apurado.** Se leen solo el título, el resumen, la introducción, las figuras y la conclusión. ¿Ese lector entiende el problema, por qué importa, qué se encontró y qué se lleva? ¿Suena a un colega que sabe de qué habla? Gabriel juzga el nivel de un artículo por las primeras oraciones del resumen y de la introducción. Las dos primeras del resumen contextualizan el problema y se entienden enteras en una lectura. No entran en detalles de la literatura ni en las cifras de un estudio que no es este. La introducción empieza suave, situando el área y por qué importa, antes de lo técnico (indicación del 29 de octubre). Antes, la primera oración del resumen y la de la introducción se leen junto a las primeras oraciones reales de `docs/GENERO.md`, porque son las que deciden si el revisor sigue leyendo. ¿Hace lo que hacen ellas? Sitúan el área o plantean el problema con el término de la tarea, afirman algo preciso y no traen cifras. Leída al pie de la letra, ¿está bien escrita? Un «may» que la vuelve cierta sin decir nada, o un referente vago como «that part», la arruinan aunque tenga la forma correcta. En el v5 de la prueba, «In domestic audio, part of the speech may be reproduced by a television (TV), and some applications must reject that part» tenía la forma del género y esos dos defectos.
- **El lector apurado, en frío.** Quien escribe sabe lo que el artículo quiere decir y lo lee en el resumen aunque no esté. Por eso, con el cuerpo estable, dos subagentes sin contexto lo leen en frío con las consignas de `plantillas/LECTOR_APURADO.md`. Uno lee solo el título y el resumen. El otro lee además las preguntas, los epígrafes con la tabla y la conclusión, como un revisor con cinco minutos. Cada uno dice con sus palabras qué se encontró y cuál es la respuesta a la pregunta del título. Dice también qué haría distinto en su propio trabajo y si eso es nuevo o de manual, qué tuvo que releer, qué no se cree y en qué difieren el resumen y la conclusión. Un tercero, con el perfil de un colega de un área vecina que no conoce las técnicas del artículo, lee la página 1 de a un párrafo y marca cada palabra sin referente, cada afirmación sin apoyo y si falta la motivación del estudio. Por qué. El 10 de noviembre de 2026 un coautor de ERC-LM marcó doce problemas así en la página 1 del v18, que los dos primeros lectores no habían visto porque preguntaban por conclusiones. Esta tercera consigna encontró 8 o 9 de los 12 con una regla fijada antes. Sus respuestas se cotejan con el registro de afirmaciones. Hay un problema en cuatro casos.
  1. El lector se lleva una conclusión más fuerte o más débil que la del artículo.
  2. No encuentra la respuesta a la pregunta del título.
  3. La recomendación, aplicada al caso del propio artículo, lleva a la conclusión contraria.
  4. Una lección que el artículo sostiene no aparece en su lista.

  Cada problema se piensa hasta su causa, como en las otras pasadas. Lo que piden y el cuerpo ya resuelve, o el contenido que se sacó a propósito, no se adopta, y la decisión queda en la lectura. Las fallas que esta lectura encontró en el v17 de ERC-LM, y cómo las resolvió el v18, están en `referencias/ejemplo_erclm_v17_v18.md`. Gabriel aprobó la prosa del v18 como ejemplo. Por qué. El 3 de noviembre de 2026 Gabriel preguntó si un investigador independiente que lee con poco tiempo se lleva del v17 conclusiones útiles y fáciles de encontrar. El v17 era correcto frente a su registro. Pero su resumen no respondía el título y daba una cifra sin referente. Su recomendación, además, tenía dos pasos que, aplicados al propio caso, le daban al ajuste fino el crédito que el artículo cuestionaba. Las pasadas de quien escribía no lo habían visto.

  «Antes, la primera oración del resumen y la de la introducción se leen solas… ¿Podría abrir otro artículo? ¿Qué aprende de ella un experto? ¿Dice de qué trata el artículo?» [REFUTADO 2026-10-29 por Gabriel, que rechazó la apertura del v6 que esas preguntas produjeron («On a public benchmark of domestic recordings, none of eight off-the-shelf speech detectors exceeds the F1 of the all-positive baseline by more than 0.055…»), y por el corpus de ICASSP, donde casi todas las primeras oraciones podrían abrir otro artículo del mismo tema y ninguna abre con un resultado. La primera oración es una introducción liviana al problema, como Gabriel pidió el 26 de octubre.]
- **El largo.** ¿Qué dice el artículo? Una o como mucho dos cosas, bien dichas y fundadas. Si el texto no se entiende y está al límite de páginas, antes de compactar se listan los resultados con lo que cada uno le pide explicar al texto, y se sacan los que no sostienen esas dos cosas, aunque sean buenos. Pueden ser otro artículo. Después se recorta lo que no mueve el argumento y nunca lo que el lector necesita para seguir (`lo_aprendido.md`, «Ajustar al límite de páginas»). Por qué. El 3 de noviembre de 2026 Gabriel juzgó que el v10 de ERC-LM, con once resultados en cuatro páginas, no era claro para un lector humano después de varias vueltas, porque se había compactado en lugar de recortar contenido. Antes de sacar contenido se buscan en el PDF las líneas cortas con `scripts/lineas_cortas.py`, en general la última de un párrafo con una palabra o menos de unos 7 caracteres, que ocupan un renglón entero. Se reescribe el párrafo para que esa palabra suba a la línea anterior, con un término más preciso o sin una palabra que sobra, nunca sacando una premisa ni un referente, y cada una gana un renglón. Por qué. Gabriel lo sugirió el 3 de noviembre de 2026 al pedir el v18 de ERC-LM, cuyo cuerpo terminaba al pie de la página 4 con líneas como «rion.» y «more.».

Se termina cuando una lectura completa, de corrido, no encuentra dónde volver atrás, qué no entender ni qué no creer. Los scripts `control_tex.py`, `paginas_pdf.py` y `lineas_cortas.py` ayudan a ver lo mecánico y no deciden nada.

## 4. El jurado

Cuando una lectura completa ya no encuentra nada, el resumen y la introducción van al jurado (`referencias/jurado.md`).
1. `scripts/jurado.py extraer` los pasa a texto plano y `jurado.py rasgos` los compara con el corpus del género. Si las cifras o la primera oración quedan fuera de lo que hacen los publicados, se piensa por qué antes de seguir.
2. `jurado.py armar` pone el resumen entre cuatro resúmenes publicados de la mitad del jurado, y lo mismo con la introducción y con la apertura (título, dos primeras oraciones del resumen y primer párrafo de la introducción), en cuatro grupos de cada uno con una semilla nueva por vuelta.
3. Cada grupo lo juzga un subagente distinto, de tipo Explore para que no cargue las reglas del proyecto y con el modelo opus, el único que en la validación separó solo lo que Gabriel aprobó de lo que rechazó. Lee solo su archivo y devuelve el JSON.
4. `jurado.py puntuar` aplica la regla, fijada antes de ver un veredicto. Pasa si ni el resumen ni la introducción quedan en el cuarto peor de los publicados ni los señalan para reescribir más seguido que a ellos. La apertura se juzga aparte, porque el texto entero puede tapar una apertura débil, y tiene que quedar al menos en la mitad mejor de los publicados.

Si no pasa, `informe.md` trae por qué cada juez lo puso último o lo señaló. Cada motivo es un síntoma, y su causa se piensa como en las pasadas antes de tocar el texto. Si la causa está en el orden, se vuelve al esquema. Después de tres vueltas sin pasar, se le lleva a Gabriel el informe. El jurado es un piso, no la meta. El v7 de ERC-LM quedó muy por encima del publicado típico. Cuando Gabriel rechaza un texto que el jurado aprobó, o al revés, el caso se suma a la validación y se revisa el jurado antes de volver a usarlo.

## 5. Antes de entregar

Quien entrega lee el PDF entero, de corrido, como lo leería un revisor exigente del área y como lo va a leer Gabriel, sin una lista en la mano. En `docs/REVISION_v<N>.md` escribe su veredicto honesto, lo que funciona, lo que no y por qué. Si escribió otra sesión, esta lectura no se delega ni se reemplaza por su informe, porque es el mismo modelo. A Gabriel se le dice dónde está el PDF, qué se leyó y cómo, qué dijeron el jurado y los lectores en frío, qué cambió y qué decide él.

Se entrega una sola versión, la que el proceso dejó lista, correcta y definitiva para entregar. Las variantes y las comparaciones entre versiones de la skill son pruebas internas y no se le presentan a Gabriel como opciones para elegir. Si quedan defectos conocidos, se corrigen antes de entregar o se dicen junto a esa única versión. Por qué. El 3 de noviembre de 2026 Gabriel aclaró que quiere que un agente produzca, desde el repo de un proyecto, un resultado único, correcto y definitivo, y que no quiere tener que elegir entre dos.

## 6. Con los comentarios de Gabriel

1. Se extraen con `scripts/anotaciones_pdf.py` si vienen en un PDF, y se guardan textuales en `docs/COMENTARIOS_<autor>_v<N>.md`.
2. Para cada comentario se piensa qué vio Gabriel que las pasadas no vieron y por qué no lo vieron. Esa respuesta es la lección. Se busca el mismo problema en todo el artículo.
3. Los comentarios sobre una sección entera vuelven al esquema.
4. Se escribe una versión nueva en un archivo nuevo, y se repiten las pasadas.
5. En el mismo turno, la lección va a `referencias/indicaciones_gabriel.md`, con fecha y porqué, y si cambia cómo se trabaja, también a este plan.
6. Cuando Gabriel pasa revisiones de otros sin haberlas leído, quien escribe decide qué es pertinente. Verifica cada afirmación de la revisión contra la evidencia, adopta lo que corrige un error o hace legible lo que ya está, no adopta lo que vuelve a sumar contenido recortado ni lo que la evidencia desmiente, y deja la decisión de cada sugerencia, con su porqué, en `docs/LECTURA_v<N>.md`. Lo que solo puede decidir Gabriel se le pregunta. Por qué. El 3 de noviembre de 2026 Gabriel pasó dos revisiones del v12 de ERC-LM diciendo que no las había revisado y que la decisión de su pertinencia recaía en el agente.
7. Una versión que aplica revisiones de otros se compara con la última que Gabriel aprobó o pidió, por palabras (`git diff --no-index --word-diff`), y cada cambio se lee en los dos textos. Para cada uno se pregunta si la oración nueva se lee tan de corrido como la vieja, si conserva sus referentes y si conserva los intervalos que sostienen lo que afirma. Lo que se agrega se paga sacando contenido, nunca comprimiendo lo que ya estaba claro. Lo que la comparación encuentre perdido vuelve, salvo que fuera un error. Por qué. El 3 de noviembre de 2026 Gabriel preguntó si el v14 de ERC-LM había perdido claridad frente a las versiones que él aprobó. La revisión del v13 había controlado que cada sugerencia de los analistas estuviera bien aplicada y no qué se perdía, y la comparación con el v12 encontró quince lugares peores, entre ellos dos referentes rotos y un intervalo que ya no sostenía su afirmación.

## 7. Con evidencia nueva sobre un borrador vigente

Cuando Gabriel pide sumar resultados a un borrador cuyo estilo ya se trabajó con él, se parte de la versión vigente en un archivo nuevo y se conservan su estilo, sus partes y sus preguntas. Lo nuevo entra en ellas, con un esquema escrito solo de lo que cambia, y no abre secciones propias si cabe en una parte que ya existe. Para entrar en el límite de páginas se recorta lo que no mueve el argumento y pasa al apéndice, nunca lo que el lector necesita para seguir. Si lo nuevo sostiene una afirmación distinta de las que el artículo ya dice, se le avisa a Gabriel antes de sumarlo, porque puede ser otro artículo (pasada «El largo»). Después siguen las pasadas de la sección 3 sobre el PDF entero y la lectura propia antes de entregar. Por qué. El 3 de noviembre de 2026 Gabriel pidió actualizar el v8 de ERC-LM con la búsqueda de prompts y un segundo modelo, manteniendo el estilo del borrador.

## Lo que hay en la carpeta

- `referencias/proceso_erclm.md` cuenta cómo fueron las vueltas del artículo de ERC-LM, del v5 al v7.
- `referencias/ejemplo_erclm_v6_v7.md` muestra los textos de esas vueltas, antes y después, con el comentario de Gabriel que llevó a cada cambio.
- `referencias/lo_aprendido.md` junta lo que dejaron las reflexiones, ordenado por tema.
- `referencias/indicaciones_gabriel.md` es el registro fechado de las indicaciones de Gabriel.
- `referencias/ejemplo_registro.md` y `referencias/ejemplo_lectura_literal.md` muestran lo que falló en la prueba desde cero del 27 y 28 de octubre, en la que borradores escritos con reglas sonaban ingenuos o no resistían una lectura seria. `referencias/ejemplo_lenguaje_cientifico.md` muestra el v4 de esa prueba, que ya se leía como una línea pero no tenía un lenguaje suficientemente científico.
- `referencias/genero_icassp.md` dice cómo abren y siguen el resumen y la introducción en 49 artículos de ICASSP, con los desvíos de las versiones rechazadas de la prueba.
- `referencias/jurado.md` explica el jurado, su regla y su validación contra los veredictos de Gabriel.
- `referencias/ejemplo_prueba_v7_v8.md` muestra las aperturas del v7 y del v8 de la prueba, con lo que dijo Gabriel y qué paso de la skill produjo cada cambio. El v8 es el primer texto escrito desde cero con la skill que Gabriel aprobó.
- `referencias/ejemplo_erclm_v17_v18.md` muestra el resumen y la conclusión del v17 y del v18 de ERC-LM, con lo que vieron los lectores en frío y por qué cambió cada oración. Gabriel aprobó la prosa del v18 como ejemplo.
- `referencias/lecturas_icassp.md` tiene la lectura de a un párrafo de tres artículos de ICASSP muy citados.
- `plantillas/` tiene la ficha, el género, el esquema, los comentarios, la lectura, la revisión, un esqueleto LaTeX en formato ICASSP y un workflow que compila sin LaTeX local.
- `scripts/` tiene `anotaciones_pdf.py`, `paginas_pdf.py`, `lineas_cortas.py` y `control_tex.py`, que se corren con `python -I` y necesitan `pypdf`, y `corpus_arxiv.py` y `jurado.py`, que solo usan la biblioteca estándar.
