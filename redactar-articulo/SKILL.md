---
name: redactar-articulo
description: Plan iterativo para escribir o corregir un artículo científico con Gabriel Bibbó, de cualquier tema y lugar de publicación. El agente arma la historia y el esquema, escribe, compila y lee su propio PDF de a un párrafo como un lector que no conoce el trabajo, anota dónde ese lector se pierde, reflexiona sobre por qué y reescribe, en varias pasadas con una pregunta distinta cada una, hasta que una lectura completa no encuentra nada. Cargar antes de escribir o reescribir cualquier parte del artículo, al recibir comentarios de coautores o revisores (también anotaciones en un PDF) y antes de entregar un PDF. Lo aprendido y las indicaciones de Gabriel están en referencias, para consultar al reflexionar sobre un problema concreto.
---

# Redactar un artículo

Creada el 26 de octubre de 2026 con el artículo de ERC-LM (workshop de ICASSP 2027) y rehecha el 28 de octubre. Hasta ese día era una lista de reglas, y los borradores que una sesión escribió desde cero con ella cumplían las reglas y aun así eran poco claros y poco lineales. Gabriel señaló que lo que produjo el v7 de ERC-LM no fueron reglas sino un plan iterativo, en el que el agente leía su propia redacción y reflexionaba sobre ella, y pidió que la skill replique eso.

**Gabriel tiene experiencia redactando artículos y sus indicaciones mandan** sobre las guías externas, las skills de terceros y los hábitos del modelo. Cada indicación nueva suya se asienta en el mismo turno en `referencias/indicaciones_gabriel.md`, con fecha y porqué, y si cambia cómo se trabaja, también en este plan. La copia canónica está en el repo privado `gbibbo/claude-skills`, carpeta `redactar-articulo`. Si esta copia vive dentro de un proyecto, el cambio se hace en las dos en el mismo turno.

## La idea

Un artículo claro no sale de cumplir reglas. Sale de escribir, leer lo escrito como lo leería otro, darse cuenta de dónde ese lector se pierde, entender por qué y reescribir, varias veces. Así se hizo el artículo de ERC-LM del v5 al v7 (`referencias/proceso_erclm.md`).
- Cada vuelta tuvo una sola pregunta, y el PDF se leyó entero con esa pregunta.
- Cada problema se pensó hasta su causa antes de tocarlo.
- Muchas secciones se rehicieron desde el esquema en lugar de parchearse.
- Entre vuelta y vuelta, Gabriel leía y marcaba lo que el agente no había visto.

Un humano lee de a un párrafo y solo sabe lo que ya leyó. Un modelo ve el texto entero de golpe y no nota lo que a un humano le falta. Por eso cada lectura se hace de a un párrafo, sin mirar lo que sigue, y se escribe qué entiende el lector en cada punto. El texto no fue claro si en algún momento el lector tiene que volver atrás, no entiende por qué se afirma algo o no se lo cree.

`referencias/lo_aprendido.md` junta lo que dejaron esas reflexiones, por ejemplo cómo se arma un resumen, qué hacer con las citas, el registro, las partes o cada oración en serio. Sirve para entender un problema que una lectura ya encontró. No se escribe con esa lista al lado ni se la usa para controlar si se cumplió. Una pasada que solo controla reglas no es una lectura.

## 1. Antes de escribir

1. **La ficha.** Lo propio del artículo va en `docs/FICHA_articulo.md` (`plantillas/FICHA.md`). Ahí van estas cosas.
   - el lugar y sus límites
   - las partes y el glosario
   - lo congelado
   - cómo se compila y dónde se deja el PDF para Gabriel.

   Si Gabriel no está, cada duda va a `docs/PREGUNTAS.md` con el valor elegido mientras tanto, y se sigue.
2. **Entender el material.** Hay que saber de dónde sale cada cifra y qué dice de verdad. Eso se logra recalculándola y comparándola con la respuesta trivial. Las dudas sobre el contenido se le dicen a Gabriel aparte. La skill se ocupa de la prosa y no cambia el contenido (`lo_aprendido.md`, «Del material al argumento»).
3. **La historia en cinco oraciones.** Se escribe sin mirar nada.
   1. El problema.
   2. Por qué le importa a un colega del área.
   3. Qué se hizo.
   4. Qué se encontró.
   5. Qué cambia para quien lo lea.

   Después se lee como la leería ese colega. ¿Entiende el problema? ¿Le importa? ¿La última oración le dice algo que no sabía? Si la historia no sale o no convence, todavía no se sabe qué se quiere decir, y escribir el artículo no lo va a resolver. Se piensa más o se le pregunta a Gabriel.
4. **El esquema.** Va una oración por párrafo, con qué afirma y por qué viene después del anterior (`plantillas/ESQUEMA.md`). Las partes salen de esta historia, no de otro artículo. Se lee el esquema solo, de corrido, como una versión corta del artículo, y se le hacen estas preguntas.
   - ¿Es una línea?
   - ¿Cada párrafo sale del anterior?
   - ¿Hay algo que el lector necesita y todavía no tiene?

   Se corrige hasta que se lea como una línea. Corregir el esquema cuesta mucho menos que corregir el texto.
5. **El vocabulario del área.** La historia se escribe en palabras comunes para probar la idea, pero el artículo no hereda ese registro. Para cada concepto se busca el término que usa la literatura del área, el de los trabajos que se citan y el de los artículos del lugar, y se lo anota en el glosario del esquema. Las partes se nombran también así. Un término establecido del área no es jerga. Jerga es la etiqueta que inventa una comunidad chica o un solo trabajo, como «Task LoRAs». El v7 de ERC-LM tomó «criterion» de la teoría de detección de señales. En el v4 de la prueba, en cambio, las partes se llamaron «threshold» y «TV speech» para que se entendieran sin definirse, y Gabriel juzgó que el lenguaje no era suficientemente científico.

## 2. El primer borrador

Se escribe todo siguiendo el esquema, sin pulir.
1. Primero la figura y la tabla, que anclan los resultados.
2. Después los resultados y el método.
3. Después la introducción y el trabajo relacionado.
4. Al final el resumen y el título.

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
4. **Reescribir y compilar.**

Las preguntas van en este orden, y una pasada puede pedir que se repita otra anterior.

- **La línea.** ¿Cada párrafo sale del anterior y lleva al siguiente? ¿Hay un momento en que el lector no sabe por qué está leyendo eso, o en que algo se afirma antes de mostrarse?
- **Lo que el lector tiene.** ¿Se usa algo antes de que el lector lo tenga, sea un término, una sigla, una convención o una cita? ¿Se le explica algo que un lector del área ya sabe? ¿Un concepto tiene dos nombres, o un nombre nombra dos cosas?
- **Cada oración en serio.** Leída sola y al pie de la letra, ¿es verdad, le dice al experto algo que no sabía y se lee de corrido? Está desarrollada en `lo_aprendido.md`, «Cada oración se toma en serio».
- **El lenguaje del área.** Antes de esta pasada se lee un texto de referencia escrito en el lenguaje del área, por ejemplo los fragmentos del v7 en `referencias/ejemplo_erclm_v6_v7.md` o un párrafo de un artículo muy citado del lugar. Recién después se vuelve al propio PDF. Para cada oración del resumen y de la introducción, y para cada afirmación de los resultados y la conclusión, la pregunta es qué concepto técnico expresa y si lo dice con el término y el predicado que usaría ese texto. Un verbo de todos los días («say», «mix», «leave out», «beat», «carry», «fix», «measure apart») suele estar ocupando el lugar de uno preciso («is uninformative about», «conflates», «is threshold-independent», «exceeds», «isolate»). `referencias/ejemplo_lenguaje_cientifico.md` muestra oraciones del v4 de la prueba junto a cómo las escribiría el área.
- **El revisor apurado.** Se leen solo el título, el resumen, la introducción, las figuras y la conclusión. ¿Ese lector entiende el problema, por qué importa, qué se encontró y qué se lleva? ¿Suena a un colega que sabe de qué habla? Antes, la primera oración del resumen y la de la introducción se leen solas, porque son las que deciden si el revisor sigue leyendo.
  - ¿Podría abrir otro artículo?
  - ¿Qué aprende de ella un experto?
  - ¿Dice de qué trata el artículo?

  Que se lea suave no quiere decir que informe. En el v5 de la prueba, «In domestic audio, part of the speech may be reproduced by a television (TV), and some applications must reject that part» pasó todas las pasadas, también la lectura de quien entregaba, y Gabriel la marcó. Era casi la misma oración que la lectura literal ya había señalado en el v2.
- **El largo.** ¿Qué no mueve el argumento? Se recorta eso y nunca lo que el lector necesita para seguir (`lo_aprendido.md`, «Ajustar al límite de páginas»).

Se termina cuando una lectura completa, de corrido, no encuentra dónde volver atrás, qué no entender ni qué no creer. Los scripts `control_tex.py` y `paginas_pdf.py` ayudan a ver lo mecánico y no deciden nada.

## 4. Antes de entregar

Quien entrega lee el PDF entero, de corrido, como lo leería un revisor exigente del área y como lo va a leer Gabriel, sin una lista en la mano. En `docs/REVISION_v<N>.md` escribe su veredicto honesto, lo que funciona, lo que no y por qué. Si escribió otra sesión, esta lectura no se delega ni se reemplaza por su informe, porque es el mismo modelo. A Gabriel se le dice dónde está el PDF, qué se leyó y cómo, qué cambió y qué decide él.

## 5. Con los comentarios de Gabriel

1. Se extraen con `scripts/anotaciones_pdf.py` si vienen en un PDF, y se guardan textuales en `docs/COMENTARIOS_<autor>_v<N>.md`.
2. Para cada comentario se piensa qué vio Gabriel que las pasadas no vieron y por qué no lo vieron. Esa respuesta es la lección. Se busca el mismo problema en todo el artículo.
3. Los comentarios sobre una sección entera vuelven al esquema.
4. Se escribe una versión nueva en un archivo nuevo, y se repiten las pasadas.
5. En el mismo turno, la lección va a `referencias/indicaciones_gabriel.md`, con fecha y porqué, y si cambia cómo se trabaja, también a este plan.

## Lo que hay en la carpeta

- `referencias/proceso_erclm.md` cuenta cómo fueron las vueltas del artículo de ERC-LM, del v5 al v7.
- `referencias/ejemplo_erclm_v6_v7.md` muestra los textos de esas vueltas, antes y después, con el comentario de Gabriel que llevó a cada cambio.
- `referencias/lo_aprendido.md` junta lo que dejaron las reflexiones, ordenado por tema.
- `referencias/indicaciones_gabriel.md` es el registro fechado de las indicaciones de Gabriel.
- `referencias/ejemplo_registro.md` y `referencias/ejemplo_lectura_literal.md` muestran lo que falló en la prueba desde cero del 27 y 28 de octubre, en la que borradores escritos con reglas sonaban ingenuos o no resistían una lectura seria. `referencias/ejemplo_lenguaje_cientifico.md` muestra el v4 de esa prueba, que ya se leía como una línea pero no tenía un lenguaje suficientemente científico.
- `referencias/lecturas_icassp.md` tiene la lectura de a un párrafo de tres artículos de ICASSP muy citados.
- `plantillas/` tiene la ficha, el esquema, los comentarios, la lectura, la revisión, un esqueleto LaTeX en formato ICASSP y un workflow que compila sin LaTeX local.
- `scripts/` tiene `anotaciones_pdf.py`, `paginas_pdf.py` y `control_tex.py`, que se corren con `python -I` y necesitan `pypdf`.
