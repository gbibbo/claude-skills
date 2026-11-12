---
name: escritura-clara
description: Procedimiento para redactar o revisar, en español o en inglés, textos que no son artículos científicos (correos, informes, instrucciones, documentación, comunicados, resúmenes, textos administrativos o legales explicados a quien no es del área), de modo que el lector al que van dirigidos encuentre lo que necesita, lo entienda en la primera lectura y pueda usarlo. Cargar cuando Gabriel pida escribir, reescribir, aclarar, simplificar o revisar la claridad de un texto, o cuando un texto para otra persona tenga que salir bien. Se fija el lector y el propósito, se ordena el documento, se lee el borrador de a un párrafo como ese lector, y al revisar un texto existente se controla que no cambie lo que dice. Trae un catálogo de reglas con cita a guías oficiales de lenguaje claro (RAE y ASALE, Agesic, Comisión Europea, SEC, guías federales de Estados Unidos y GOV.UK) y las preferencias de estilo de Gabriel. Para un artículo científico se usa redactar-articulo.
---

# Escritura clara

**Estado. En desarrollo, sin validar.** El piloto del 11 de noviembre de 2026 dio que esta versión no mejora los textos frente a pedirlos sin skill (ganó 3 casos, perdió 7 y empató 2, `referencias/piloto_20261111.md`). No se instala ni se usa como skill aprobada hasta que una prueba nueva pase y Gabriel la apruebe. Lo que falta hacer está en `CONTINUAR.md`.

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

El procedimiento se achica con el texto. Para un mensaje de pocas líneas, la ficha se piensa y no se escribe, hay un solo borrador y una sola lectura como el lector. Para un documento de varias páginas, cada paso deja sus notas en un archivo de trabajo. Lo que no se saltea nunca es fijar el lector antes de escribir, leer el texto entero como ese lector antes de entregar y, si se revisó un texto ajeno, el control de fidelidad.

## 1. La ficha

Antes de escribir o de tocar un texto se responden cinco preguntas.

1. **Quién lee** y qué sabe ya del tema. Si hay varios lectores, cuál decide o actúa.
2. **Para qué lee.** Qué tiene que poder hacer, decidir o saber al terminar. Se escribe como una acción («decidir si acepta la entrega parcial», «configurar la cola sin ayuda»).
3. **Cómo lee.** De corrido una vez, de apuro en el teléfono, o como consulta a la que vuelve.
4. **Idioma, registro y trato.** Español o inglés, la variedad, y cómo se le habla (vos, tú, usted, you).
5. **El modo y su límite.**
   - `redactar`. El texto se escribe desde notas, datos o una conversación. La fuente de verdad son esas notas.
   - `revisar`. Hay un texto y se mejora. La fuente de verdad es ese texto, y el grado de intervención es uno de tres.
     - `pulir`. Se tocan oraciones y palabras. No se mueve, no se saca y no se agrega nada.
     - `reescribir`. Se puede reordenar, partir, titular y pasar a lista o a tabla. Todo el contenido se conserva. Es el grado por defecto.
     - `adaptar`. Además se puede sacar lo que ese lector no necesita y agregar la explicación que le falta. Lo que se saca y lo que se agrega se le informa a Gabriel.

Si Gabriel no dijo quién lee y se puede inferir del texto o del pedido, se infiere y se le dice en una línea al entregar. Se le pregunta solo cuando dos lectores posibles pedirían textos distintos y nada permite elegir. Si falta un dato que el texto necesita (una fecha, un link, un nombre), se pide antes de escribir.

Una versión clara de un texto que obliga (una ley, un contrato, una resolución) explica el original y no lo reemplaza. Se dice así en la entrega, y el grado por defecto es `reescribir` con todas las condiciones y excepciones adentro.

## 2. El documento

Primero se trabaja el todo. Corregir oraciones de un documento mal ordenado no lo arregla.

1. **El inventario.** En modo `revisar`, antes de cambiar nada se listan las afirmaciones del original, numeradas, cada una con sus cifras, sus condiciones, sus excepciones y quién hace qué. En modo `redactar` se hace lo mismo con las notas. Esa lista es contra lo que se controla la fidelidad al final. Donde el original admite dos lecturas, se anotan las dos.
2. **Lo principal.** Se escribe en una o dos oraciones lo que ese lector tiene que saber o hacer. Si no sale, todavía no se sabe qué quiere decir el texto, y se piensa más o se le pregunta a Gabriel. Lo principal va al comienzo del documento, salvo que el género pida otra cosa.
3. **El orden.** Se arma un esquema de una línea por bloque, en el orden de las preguntas o de los pasos del lector, no en el orden en que las cosas pasaron ni en el que se le ocurrieron a quien escribe. Se lee el esquema solo. ¿Cada bloque sale del anterior? ¿El lector necesita en algún bloque algo que llega después?
4. **Lo que sobra y lo que falta.** Para cada bloque, si ese lector lo necesita. Para cada término, sigla o referencia, si ese lector lo tiene. En `redactar` y en `adaptar` se saca y se agrega. En `reescribir` no se saca. Se mueve al final lo secundario.
5. **La forma.** Títulos que dicen lo que hay debajo, una lista para pasos o para elementos paralelos, una tabla cuando hay casos con su consecuencia. Solo donde ayudan a ese lector y donde el formato de destino los admite. Un correo de tres párrafos no lleva títulos.

Las reglas de este nivel están en `referencias/reglas_comunes.md`, secciones «Proceso» y «Documento».

## 3. El texto

Se escribe o se reescribe siguiendo el esquema, y después se lee.

1. **Leer de a un párrafo, como el lector de la ficha, sin mirar lo que sigue.** Un modelo ve el texto entero de golpe y no nota lo que a una persona le falta. Después de cada párrafo se anota qué sabe el lector ahora y dónde se trabó. Estos son los tropiezos que cuentan.
   - Tuvo que releer una oración.
   - Encontró una palabra, una sigla o una referencia que no tiene.
   - No sabe quién hace la acción, o a qué se refiere un «esto», un «lo anterior» o un «dicho».
   - No sabe qué tiene que hacer, o si algo es obligatorio u optativo.
   - No sabe por qué le están contando eso.
2. **Nombrar la causa antes de tocar.** Para cada tropiezo se busca por qué pasó, con el catálogo a mano (`reglas_comunes.md`, y `reglas_es.md` o `reglas_en.md` según el idioma del texto, solo la que corresponde). Si varios tropiezos tienen la misma causa, se arregla la causa. Si la causa está en el orden, se vuelve al paso 2.
3. **Reescribir** lo que tropezó, y volver a leer ese tramo.
4. **Cada oración, sola.** Una segunda lectura, oración por oración. ¿Se ve quién hace qué? ¿Tiene una idea principal? ¿Cada palabra sobrevive a la prueba de borrarla? ¿El mismo concepto lleva siempre el mismo nombre?

No se simplifica el contenido para que el texto parezca fácil. Lo difícil se explica o se ordena. Un término técnico que el lector necesita se conserva y se define la primera vez.

## 4. La fidelidad

Vale siempre en modo `revisar`, y en modo `redactar` contra las notas. Tiene dos controles y los dos son obligatorios, porque cada uno ve lo que el otro no.

1. **El control mecánico.** `python -I scripts/fidelidad.py original.txt revisado.txt` compara cifras, citas textuales, direcciones, código, siglas, nombres propios, negaciones, condiciones, verbos de obligación y cuantificadores. Lo que marca como falta o sobra se corrige o se justifica. Los avisos se leen uno por uno. Un «salvo» o un «no» que desapareció casi siempre es un cambio de sentido.
2. **La comparación de afirmaciones.** Con el inventario del paso 2 en la mano, para cada afirmación numerada se busca dónde quedó en el texto nuevo y se marca igual, cambió o falta. Después se recorre el texto nuevo buscando afirmaciones que no están en el inventario, que son agregados. En cada una se miran estas relaciones, que una lista de palabras no ve.
   - Quién hace qué y a quién.
   - Obligación, permiso o posibilidad (debe, puede, podría).
   - La condición y la excepción, y a qué parte de la oración se aplican.
   - La causa y la consecuencia.
   - El orden en el tiempo y los plazos, con su punto de partida.
   - El alcance (todos, algunos, solo) y el grado de certeza (es, suele, estimamos).

Lo que cambió o falta se repone, salvo lo que el grado `adaptar` permite sacar. **Lo dudoso se marca y no se resuelve en silencio.** Si el original es ambiguo, el texto nuevo no elige una lectura por su cuenta. Conserva la ambigüedad o se le llevan a Gabriel las dos lecturas. Si el original tiene un error de contenido, se le avisa y no se corrige por lo bajo.

Este control lo hace el mismo modelo que escribió, y por eso es un piso. En un texto que obliga o que lleva cifras que importan, se le dice a Gabriel qué afirmaciones conviene que mire él.

## 5. Antes de entregar

Quien entrega lee el texto entero, de corrido, como el lector de la ficha, sin una lista en la mano. Si en esa lectura se traba, vuelve al paso 3.

Se entrega una sola versión, la definitiva. Debajo, y solo si hay algo que decir, van unas pocas líneas.

- El lector que se supuso, si se infirió.
- Los cambios que tocan el sentido y las dudas (ambigüedades del original, posibles errores, datos que faltaban).
- En `adaptar`, qué se sacó y qué se agregó.

No va la lista de cada cambio de estilo ni el relato de cómo se llegó. Un texto para terceros se entrega listo para pegar, sin saludos ni cierres que Gabriel no pidió.

## 6. Cuando Gabriel corrige

Para cada corrección se piensa qué vio Gabriel que las lecturas no vieron y por qué. El mismo problema se busca en el resto del texto. En el mismo turno, la indicación va a `referencias/indicaciones_gabriel.md` con fecha y porqué, y si cambia cómo se trabaja, también a este procedimiento. Si esta copia vive dentro de un proyecto, el cambio se hace también en `gbibbo/claude-skills`.

## Lo que hay en la carpeta

- `referencias/reglas_comunes.md`. Las reglas que valen en español y en inglés, por nivel (proceso, documento, párrafo, oración, palabra, diseño y tono), cada una con su excepción, su ejemplo y sus fuentes.
- `referencias/reglas_es.md` y `referencias/reglas_en.md`. Las reglas propias de cada idioma, escritas en ese idioma. Se carga solo la del idioma del texto.
- `referencias/indicaciones_gabriel.md`. Las preferencias de Gabriel, fechadas, y su alcance.
- `referencias/fuentes.md`. El inventario de las fuentes, cómo se cita cada una y qué quedó afuera.
- `referencias/citas.jsonl`. La cita textual que respalda cada regla, con su localizador en la fuente.
- `referencias/piloto_20261111.md`. La prueba con que se evaluó la skill y lo que mostró.
- `scripts/fidelidad.py`. El control mecánico del paso 4.
- `scripts/verificar_citas.py`. Controla que cada regla tenga cita y que cada cita exista en su fuente. Se corre al cambiar el catálogo.
- `scripts/bajar_fuentes.py`. Vuelve a bajar las fuentes y las pasa a texto, para que el control de citas pueda correr. Necesita `pypdf`.
- `tests/`. Las pruebas de los scripts.
- `CONTINUAR.md`. El traspaso con lo que falta para que la skill quede validada.
- `pruebas/piloto_20261111/`. Los casos, las salidas, los archivos ciegos, los veredictos y la regla del piloto.
- `construccion/`. Las extracciones por fuente y los scripts con que se armó el catálogo.
