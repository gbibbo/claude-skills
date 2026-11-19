---
name: escritura-clara
description: Procedimiento para redactar o revisar, en español o en inglés, textos que no son artículos científicos (correos, informes, instrucciones, documentación, comunicados, resúmenes, textos administrativos o legales explicados a quien no es del área), de modo que el lector al que van dirigidos encuentre lo que necesita, lo entienda en la primera lectura y pueda usarlo. Cargar cuando Gabriel pida escribir, reescribir, aclarar, simplificar o revisar la claridad de un texto, o cuando un texto para otra persona tenga que salir bien. Se fija el lector y el propósito, se ordena el documento, se lee el borrador de a un párrafo como ese lector, y al revisar un texto existente se controla que no cambie lo que dice. Trae un catálogo de reglas con cita a guías oficiales de lenguaje claro (RAE y ASALE, Agesic, Comisión Europea, SEC, guías federales de Estados Unidos y GOV.UK) y las preferencias de estilo de Gabriel. Para un artículo científico se usa redactar-articulo.
---

# Escritura clara

**Estado. Cerrada el 19 de noviembre de 2026 sin validar, como material de consulta. En cuatro pilotos no mostró que mejore los textos frente a pedirlos sin ella, y no se instala como skill.** En el último, a ciegas, Gabriel empató los cuatro casos (`referencias/piloto_20261118.md`). En el anterior pasó la prueba de los jueces automáticos y la lectura a ciegas de Gabriel no la confirmó (prefirió la skill en 1 de 4 casos, el base en 2 y empató 1). El piloto del 11 de noviembre de 2026 dio que la primera versión no mejora los textos frente a pedirlos sin skill (ganó 3 casos, perdió 7 y empató 2, `referencias/piloto_20261111.md`). El 12 de noviembre se corrigió el procedimiento con las causas que mostró ese piloto, y un segundo piloto con casos nuevos dio incierto (ganó 6, perdió 4 y empató 2, `referencias/piloto_20261112.md`). El 17 de noviembre, con dos correcciones más, un tercer piloto dio que la skill mejora (ganó 8, perdió 1 y empató 3, `referencias/piloto_20261117.md`). Lo que vale como consulta es el catálogo con sus citas, `scripts/fidelidad.py` y las indicaciones de Gabriel. El cierre está en `CONTINUAR.md`.

Creada el 11 de noviembre de 2026 a pedido de Gabriel, a partir de las guías de lenguaje claro que cita el proyecto de ley uruguayo de Lenguaje Claro (Carpeta 544/2026) y de las que se sumaron al buscarlas. Es independiente de `redactar-articulo`. La copia canónica está en el repo privado `gbibbo/claude-skills`, carpeta `escritura-clara`.

## La idea

Un texto es claro cuando la persona para la que se escribió encuentra lo que necesita, entiende lo que encuentra y puede usarlo. Es la definición de la norma ISO 24495-1, que acá se toma de la guía de Agesic. De ella salen cuatro preguntas que se le hacen a cualquier texto.

1. **Pertinencia.** ¿Está lo que ese lector necesita, y nada más?
2. **Encontrabilidad.** ¿Lo encuentra sin leer todo?
3. **Comprensibilidad.** ¿Lo entiende en la primera lectura?
4. **Utilidad.** ¿Puede hacer con eso lo que vino a hacer?

Ninguna de las cuatro se responde mirando el texto solo. Las cuatro dependen de quién lee y para qué. Por eso lo primero es fijar el lector, y por eso un texto no se vuelve claro por cumplir reglas. `redactar-articulo` fue una lista de reglas hasta el 28 de octubre de 2026, y los borradores escritos con ella las cumplían y seguían sin entenderse. Lo que funciona es escribir, leer lo escrito como lo leería el lector, notar dónde se traba, entender por qué y reescribir.

El catálogo de `referencias/` sirve para ese «entender por qué». Le pone nombre a un problema que la lectura ya encontró, dice cómo se arregla y cuándo el arreglo no corresponde. No se recorre regla por regla contra el texto. Un texto que cumple todas las reglas y que el lector no puede usar está mal.

## Qué manda sobre qué

1. Lo que Gabriel pide en el momento.
2. `referencias/indicaciones_gabriel.md`, sus preferencias de estilo, con el alcance que ese archivo define. No tocan citas textuales, código, términos técnicos ni formatos de sintaxis obligatoria.
3. El género o el formato obligatorio del documento (una plantilla, una norma, lo que el destinatario exige).
4. El catálogo. Dentro de él, una obligación pesa más que una recomendación, y una recomendación más que una heurística (`referencias/reglas_comunes.md` explica los tres niveles).

## El tamaño del trabajo

El procedimiento se achica con el texto. Para un mensaje de pocas líneas, la ficha se piensa y no se escribe, hay un solo borrador y una sola lectura como el lector. Para un documento de varias páginas, los pasos se siguen enteros. Lo que se entrega es el texto y las notas de entrega, y el proceso no se guarda en archivos aparte. Por qué. El 17 de noviembre de 2026 el filtro de seguridad de Fable 5.2 cortó a los cuatro escritores del piloto 3 a los que se les pedía guardar sus notas de trabajo, con el detalle `reasoning_extraction`, y a ninguno de los que no las guardaban. Lo que no se saltea nunca es fijar el lector y su pregunta antes de escribir, leer el texto entero como ese lector antes de entregar y, si se revisó un texto ajeno, el control de fidelidad.

El control de fidelidad cuida que el texto no cambie lo que dice la fuente. No es el objetivo. Un texto fiel que no contesta lo que el lector vino a buscar está mal.

## 1. La ficha

Antes de escribir o de tocar un texto se responden cinco preguntas.

1. **Quién lee** y qué sabe ya del tema. Si hay varios lectores, cuál decide o actúa. Lo que ya sabe es de donde arranca el texto.
2. **Para qué lee.** La pregunta con que llega, en sus palabras («¿esto afecta a mi empresa?», «¿cuándo me llega el pedido?»), y lo que tiene que poder hacer, decidir o saber al terminar, escrito como una acción («decidir si acepta la entrega parcial», «configurar la cola sin ayuda»).
3. **Cómo lee.** De corrido una vez, de apuro en el teléfono, o como consulta a la que vuelve.
4. **Idioma, registro y trato.** Español o inglés, la variedad, y cómo se le habla (vos, tú, usted, you). Si el texto le pide algo, qué relación tiene con quien escribe. A un cliente no se le exige, se le recuerda lo que ofreció (`referencias/indicaciones_gabriel.md`, 2026-11-16).
5. **El modo y su límite.**
   - `redactar`. El texto se escribe desde notas, datos o una conversación. La fuente de verdad son esas notas.
   - `revisar`. Hay un texto y se mejora. La fuente de verdad es ese texto, y el grado de intervención es uno de tres.
     - `pulir`. Se tocan oraciones y palabras. No se mueve, no se saca y no se agrega nada.
     - `reescribir`. Se puede reordenar, partir, titular y pasar a lista o a tabla. Todo el contenido se conserva, y se agrega lo que ese lector necesita para entender o para actuar. Es el grado por defecto cuando el lector necesita el texto entero.
     - `adaptar`. Además se puede sacar lo que ese lector no necesita. Es el grado cuando el lector pregunta por una parte del texto. Esa parte va entera, con sus condiciones y excepciones, y una sola oración, sin título ni lista, nombra lo que el original trata además y no se explica. Lo que se saca se le informa a Gabriel.

**Lo que se agrega.** En `redactar`, `reescribir` y `adaptar` se agrega lo que ese lector necesita para entender o para actuar y que el original o las notas dan por sabido. Puede ser una definición, la explicación de un mecanismo («por qué el ejemplo tarda 3 segundos»), un ejemplo, una cifra calculada desde la fuente o una respuesta directa armada con lo que la fuente dice. Cada agregado es correcto, no cambia lo que dice el original y se informa en la entrega. Lo que sale del conocimiento propio y no de la fuente se informa como algo a verificar. En una revisión, un dato que no está en el original y sale del conocimiento propio no se presenta como si fuera parte de él. Si ese lector lo necesita para actuar, va en una oración que dice que viene de fuera del texto («otros artículos de la ley, que este texto no incluye, tratan los gastos de envío»). Si no lo necesita, no va. Una definición o la explicación de un término no cuenta como dato. Por qué. En el piloto del 17 de noviembre ChatGPT marcó como errores graves lo que dos versiones con skill afirmaban sobre artículos que no estaban en el material y sobre lo que haría Git con un push. En un texto que obliga, lo agregado explica y nunca suma una obligación, un plazo ni una excepción. Lo que se agrega es lo que al lector le falta, no lo que suena amable o completo, y pasa la prueba de borrarlo como cualquier otra frase (indicación de Gabriel del 16 de noviembre). Por qué. En el piloto del 11 de noviembre la regla anterior prohibía agregar en `reescribir`, y los textos con skill dejaron sin explicar justo lo que el lector más necesitaba.

Si Gabriel no dijo quién lee y se puede inferir del texto o del pedido, se infiere y se le dice en una línea al entregar. Se le pregunta solo cuando dos lectores posibles pedirían textos distintos y nada permite elegir. Si falta un dato que el texto necesita (una fecha, un link, un nombre), se pide antes de escribir. Si no hay a quién pedírselo, no se inventa. El texto dice qué falta donde el lector lo necesita («la norma no dice desde cuándo rige») y la entrega lo avisa. Lo mismo vale para lo que la fuente no dice y el lector va a preguntar. Va en una oración, en el lugar donde el lector lo necesita, y no en una sección aparte.

Una versión clara de un texto que obliga (una ley, un contrato, una resolución) explica el original y no lo reemplaza. Se dice así en la entrega. Si el lector necesita el texto entero, el grado es `reescribir`, con todas las condiciones y excepciones adentro. Si pregunta por una parte, el grado es `adaptar`. Esa parte va con todas sus condiciones y excepciones, y una sola oración nombra lo que el original regula además («El artículo regula también los plazos en horas, en meses y en años, que no se aplican a su caso»). Es una oración y no una sección con título o con lista. Lo decidió Gabriel el 17 de noviembre de 2026. En el piloto de ese día esa línea se volvió una sección en los dos casos de normas, y un juez de cada caso la marcó como lo que sobraba. Por qué. En el piloto del 12 de noviembre la versión que explicó entero un artículo sobre plazos perdió con los dos jueces frente a la que contestó solo el plazo en días por el que preguntaba la lectora.

## 2. El documento

Primero se trabaja el todo. Corregir oraciones de un documento mal ordenado no lo arregla.

1. **La respuesta.** Se escribe en una o dos oraciones la respuesta a la pregunta de la ficha, en las palabras del lector. No es un resumen del original. Si el lector pregunta «¿esto me afecta?», la respuesta empieza con sí, con no o con de qué depende. En `revisar` sale de leer el original entero una vez. Si no sale, todavía no se sabe qué quiere decir el texto, y se piensa más o se le pregunta a Gabriel. La respuesta va al comienzo del documento, salvo que el género pida otra cosa. Si el texto le pide algo al lector, el comienzo dice qué se le pide y cuántas cosas son, para que sepa que resolviéndolas termina. El texto se presenta como la solución y no como el problema, y el contexto y el porqué van después. Si el texto explica qué es algo, empieza por una definición exacta de qué hace y cómo, y una cifra va después de lo que la explica. Por qué. En el piloto del 17 de noviembre Gabriel prefirió a ciegas el correo que abría con «necesito dos cosas de usted» al que abría con una bomba de agua rota tres veces, y la definición de `git bisect` como búsqueda binaria al «about 8 test runs» de la primera línea. La única pérdida con los jueces automáticos, `en_report`, abría con el contexto y usaba una cifra antes de explicarla. Antes este paso pedía arrancar de lo que el lector ya sabe, y eso llevó a abrir con el contexto (`referencias/indicaciones_gabriel.md`, 2026-11-17). Por qué. En el piloto del 11 de noviembre este paso venía después del inventario, y los textos con skill abrieron con un resumen de la norma mientras los que ganaron abrían contestando la pregunta del lector. El cuerpo no repite la respuesta. Da lo que ella no alcanza a decir (las condiciones, los pasos, los casos). Por qué. En el piloto del 12 de noviembre la misma cuenta de un plazo apareció tres veces en un texto.
2. **El inventario.** En modo `revisar`, antes de cambiar nada se listan las afirmaciones del original, numeradas, cada una con sus cifras, sus condiciones, sus excepciones y quién hace qué. En modo `redactar` se hace lo mismo con las notas. Es una lista corta para controlar la fidelidad al final, no un análisis. Donde el original admite dos lecturas y el resto del texto no decide entre ellas, se anotan las dos.
3. **El orden.** Se arma un esquema de una línea por bloque, en el orden de las preguntas o de los pasos del lector, no en el orden en que las cosas pasaron ni en el que se le ocurrieron a quien escribe. Lo que el lector necesita para decidir o actuar va antes que la explicación de cómo se llegó. Se lee el esquema solo. ¿Cada bloque sale del anterior? ¿El lector necesita en algún bloque algo que llega después? Si es así, eso se dice en una frase donde hace falta, sin mover la respuesta del comienzo.
4. **Lo que sobra y lo que falta.** Para cada bloque, si ese lector lo necesita. Para cada término, sigla o referencia, si ese lector lo tiene. Para cada decisión o acción del lector, si tiene el dato en la forma en que lo va a usar. Quien elige entre opciones necesita cada una con su consecuencia. Quien planifica necesita la fecha más tardía posible y no solo la más probable. Lo que se puede calcular desde la fuente se calcula. Se agrega según «Lo que se agrega», en la ficha. Solo en `redactar` y en `adaptar` se saca. Lo secundario va al final.
5. **La forma.** Títulos que dicen lo que hay debajo, una lista para pasos o para elementos paralelos, una tabla cuando hay casos con su consecuencia. Solo donde ayudan a ese lector y donde el formato de destino los admite. Un correo de tres párrafos no lleva títulos. Si el destino no admite formato (un correo en texto plano, un formulario), el título va en una línea sola con una línea en blanco antes y después, cada ítem de una lista empieza su propia línea con un número o un guion, y una tabla corta se escribe con columnas alineadas con espacios. Solo una tabla que no entra en el ancho se vuelve una lista de casos. Un archivo `.txt` no dice por sí solo que el destino no admite formato. Por qué. En el piloto del 12 de noviembre un agente sacó una tabla de costos porque el archivo era `.txt`, y los dos jueces premiaron esa tabla en la otra versión.

Las reglas de este nivel están en `referencias/reglas_comunes.md`, secciones «Proceso» y «Documento».

## 3. El texto

Se escribe o se reescribe siguiendo el esquema, y después se lee.

1. **Leer de a un párrafo, como el lector de la ficha, sin mirar lo que sigue.** Un modelo ve el texto entero de golpe y no nota lo que a una persona le falta. Después de cada párrafo se mira qué sabe el lector ahora y dónde se trabó. Estos son los tropiezos que cuentan.
   - Tuvo que releer una oración.
   - Encontró una palabra, una sigla o una referencia que no tiene.
   - No sabe quién hace la acción, o a qué se refiere un «esto», un «lo anterior» o un «dicho».
   - No sabe qué tiene que hacer, o si algo es obligatorio u optativo.
   - No sabe por qué le están contando eso.
   - Le falta algo para entender o para hacer lo que vino a hacer (una explicación, un ejemplo, un dato que tendría que calcular él).
   - Lee otra vez algo que ya leyó.

   Un tropiezo no se descarta nunca, aunque parezca que no se puede arreglar. Si de verdad no se puede, se avisa en la entrega. Por qué. En el piloto del 11 de noviembre una lectura final dio «sin tropiezos» y en la misma línea anotó dos términos que el lector no tenía.
2. **Nombrar la causa antes de tocar.** Para cada tropiezo se busca por qué pasó, con el catálogo a mano (`reglas_comunes.md`, y `reglas_es.md` o `reglas_en.md` según el idioma del texto, solo la que corresponde). Si varios tropiezos tienen la misma causa, se arregla la causa. Si la causa está en el orden, se vuelve al paso 2. Una regla del catálogo o una indicación de Gabriel se aplica mirando su efecto. Si cumplirla produce otro tropiezo, como repetir lo que el lector acaba de leer, se busca la forma que evita los dos (nombrar el concepto con un nombre corto que el lector ya tiene, o acercar la definición al lugar donde se usa).
3. **Reescribir** lo que tropezó, y volver a leer ese tramo.
4. **Cada oración, sola.** Una segunda lectura, oración por oración. ¿Se ve quién hace qué? ¿Tiene una idea principal? ¿Cada palabra sobrevive a la prueba de borrarla? ¿El mismo concepto lleva siempre el mismo nombre?

No se simplifica el contenido para que el texto parezca fácil. Lo difícil se explica o se ordena. Un término técnico que el lector necesita se conserva y se define la primera vez. Los comentarios dentro del código son prosa para el lector y van en el idioma del texto. El código mismo no se toca.

## 4. La fidelidad

Vale siempre en modo `revisar`, y en modo `redactar` contra las notas. Tiene dos controles y los dos son obligatorios, porque cada uno ve lo que el otro no.

1. **El control mecánico.** `python -I scripts/fidelidad.py original.txt revisado.txt` compara cifras, citas textuales, direcciones, código, siglas, nombres propios, negaciones, condiciones, verbos de obligación y cuantificadores. Lo que marca como falta o sobra se corrige o se justifica. Los avisos se leen uno por uno. Cuando da una cifra como posible cuenta, se verifica que sea la cuenta que se hizo, porque con muchas cifras en la fuente la coincidencia puede ser casual. Un «salvo» o un «no» que desapareció casi siempre es un cambio de sentido.
2. **La comparación de afirmaciones.** Con el inventario del paso 2 en la mano, para cada afirmación numerada se busca dónde quedó en el texto nuevo y se marca igual, cambió o falta. Después se recorre el texto nuevo buscando afirmaciones que no están en el inventario, que son agregados. En cada una se miran estas relaciones, que una lista de palabras no ve.
   - Quién hace qué y a quién.
   - Obligación, permiso o posibilidad (debe, puede, podría).
   - La condición y la excepción, y a qué parte de la oración se aplican.
   - La causa y la consecuencia.
   - El orden en el tiempo y los plazos, con su punto de partida.
   - El alcance (todos, algunos, solo) y el grado de certeza (es, suele, estimamos).

Lo que cambió o falta se repone, salvo lo que el grado `adaptar` permite sacar. **Lo dudoso se marca y no se resuelve en silencio.** Si el original es ambiguo y nada en el mismo texto decide entre las lecturas, el texto nuevo no elige una por su cuenta. Conserva la ambigüedad o se le llevan a Gabriel las dos lecturas. Si otra parte del texto decide (el alcance que fija, una definición, la oración anterior), se escribe la lectura que el texto da y se informa en la entrega. Por qué. En el piloto del 11 de noviembre una versión dejó abierta una duda que el propio original resolvía y por eso no pudo contestar con un sí o un no lo que el lector preguntaba. Si el original tiene un error de contenido (la prosa dice «hola» y el código imprime hello), se corrige y se avisa en la entrega. En un texto que obliga no se corrige. Se avisa, con la lectura que parece correcta. Lo decidió Gabriel el 12 de noviembre de 2026.

Este control lo hace el mismo modelo que escribió, y por eso es un piso. En un texto que obliga o que lleva cifras que importan, se le dice a Gabriel qué afirmaciones conviene que mire él.

## 5. Antes de entregar

Quien entrega lee el texto entero, de corrido, como el lector de la ficha, sin una lista en la mano. Si en esa lectura se traba, vuelve al paso 3.

Se entrega una sola versión, la definitiva. Debajo, y solo si hay algo que decir, van unas pocas líneas.

- El lector que se supuso, si se infirió.
- Los cambios que tocan el sentido y las dudas (ambigüedades del original, posibles errores, datos que faltaban).
- Lo que se agregó, marcando lo que viene del conocimiento propio para que se verifique.
- Lo que la fuente no dice y el lector va a preguntar.
- En `adaptar`, qué se sacó.

No va la lista de cada cambio de estilo ni el relato de cómo se llegó. Un texto que Gabriel va a enviar se entrega listo para pegar, sin saludo ni cierre, porque los pone él. Un texto completo que firma otra persona, como el correo de una empresa a su clienta, lleva el saludo y el cierre que pide su género.

## 6. Cuando Gabriel corrige

Para cada corrección se piensa qué vio Gabriel que las lecturas no vieron y por qué. El mismo problema se busca en el resto del texto. En el mismo turno, la indicación va a `referencias/indicaciones_gabriel.md` con fecha y porqué, y si cambia cómo se trabaja, también a este procedimiento. Si esta copia vive dentro de un proyecto, el cambio se hace también en `gbibbo/claude-skills`.

## Lo que hay en la carpeta

- `referencias/reglas_comunes.md`. Las reglas que valen en español y en inglés, por nivel (proceso, documento, párrafo, oración, palabra, diseño y tono), cada una con su excepción, su ejemplo y sus fuentes.
- `referencias/reglas_es.md` y `referencias/reglas_en.md`. Las reglas propias de cada idioma, escritas en ese idioma. Se carga solo la del idioma del texto.
- `referencias/indicaciones_gabriel.md`. Las preferencias de Gabriel, fechadas, y su alcance.
- `referencias/fuentes.md`. El inventario de las fuentes, cómo se cita cada una y qué quedó afuera.
- `referencias/citas.jsonl`. La cita textual que respalda cada regla, con su localizador en la fuente.
- `referencias/piloto_20261111.md`, `referencias/piloto_20261112.md`, `referencias/piloto_20261117.md` y `referencias/piloto_20261118.md`. Las cuatro pruebas con que se evaluó la skill y lo que mostró cada una.
- `scripts/fidelidad.py`. El control mecánico del paso 4.
- `scripts/verificar_citas.py`. Controla que cada regla tenga cita y que cada cita exista en su fuente. Se corre al cambiar el catálogo.
- `scripts/bajar_fuentes.py`. Vuelve a bajar las fuentes y las pasa a texto, para que el control de citas pueda correr. Necesita `pypdf`.
- `tests/`. Las pruebas de los scripts.
- `CONTINUAR.md`. El traspaso con lo que falta para que la skill quede validada.
- `pruebas/piloto_20261111/`, `pruebas/piloto_20261112/`, `pruebas/piloto_20261117/` y `pruebas/piloto_20261118/`. Los casos, las salidas, los archivos ciegos, los veredictos y la regla de cada piloto.
- `construccion/`. Las extracciones por fuente y los scripts con que se armó el catálogo.
