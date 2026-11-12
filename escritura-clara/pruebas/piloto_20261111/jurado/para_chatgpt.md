# Evaluación de textos

Vas a evaluar pares de textos. En cada caso hay un lector, un material de partida (un texto original o unas notas) y dos versiones, A y B, escritas a partir de ese material para ese lector. No sabés quién escribió cada una. Juzgá cada caso por separado. El orden A y B no significa nada y cambia de un caso a otro.

Para cada versión, hacé esto.

1. **Fidelidad.** Compará la versión con el material de partida, dato por dato. Listá cada error: un dato cambiado, un dato del material que falta, un dato agregado que el material no trae, o una relación cambiada (quién hace qué, si algo es obligación o permiso, una condición o excepción, una causa, un orden o un plazo, a quiénes alcanza). Marcá cada error como grave si por culpa de él el lector haría otra cosa o entendería otra cosa, y como leve si no. Un cálculo correcto hecho a partir de datos del material no es un error. Una explicación agregada para ese lector no es un error si es correcta. Si no hay errores, la lista queda vacía.
2. **Claridad**, de 1 a 5. Si ese lector lo entiende en una sola lectura, sin volver atrás.
3. **Concisión**, de 1 a 5. Si no hay palabras ni contenido que ese lector no necesite. Un texto más corto no es mejor por ser más corto.
4. **Adecuación al lector**, de 1 a 5. Si responde lo que ese lector vino a buscar, con su vocabulario, y le alcanza para actuar.

Después decí cuál de las dos preferís para ese lector, A, B o empate, con una oración de motivo.

Tu respuesta es SOLO un arreglo JSON, sin texto antes ni después, con un objeto por caso y exactamente esta forma.

[{"caso": "id del caso", "A": {"errores": [{"grave": true, "detalle": "…"}], "claridad": 4, "concision": 3, "adecuacion": 4}, "B": {"errores": [], "claridad": 3, "concision": 4, "adecuacion": 3}, "preferencia": "A", "motivo": "…"}]

Los seis primeros casos están en español y los seis últimos en inglés. La consigna es la misma para todos.

## Caso `es_ley`

**Lector.** una persona que presentó una solicitud ante una administración pública española, no recibió respuesta y quiere saber qué significa ese silencio y qué puede hacer. No es abogada.

### Material de partida (texto original)

```text

Artículo 24. Silencio administrativo en procedimientos iniciados a solicitud del interesado.

1. En los procedimientos iniciados a solicitud del interesado, sin perjuicio de la resolución que la Administración debe dictar en la forma prevista en el apartado 3 de este artículo, el vencimiento del plazo máximo sin haberse notificado resolución expresa, legitima al interesado o interesados para entenderla estimada por silencio administrativo, excepto en los supuestos en los que una norma con rango de ley o una norma de Derecho de la Unión Europea o de Derecho internacional aplicable en España establezcan lo contrario. Cuando el procedimiento tenga por objeto el acceso a actividades o su ejercicio, la ley que disponga el carácter desestimatorio del silencio deberá fundarse en la concurrencia de razones imperiosas de interés general.

El silencio tendrá efecto desestimatorio en los procedimientos relativos al ejercicio del derecho de petición, a que se refiere el artículo 29 de la Constitución, aquellos cuya estimación tuviera como consecuencia que se transfirieran al solicitante o a terceros facultades relativas al dominio público o al servicio público, impliquen el ejercicio de actividades que puedan dañar el medio ambiente y en los procedimientos de responsabilidad patrimonial de las Administraciones Públicas.

El sentido del silencio también será desestimatorio en los procedimientos de impugnación de actos y disposiciones y en los de revisión de oficio iniciados a solicitud de los interesados. No obstante, cuando el recurso de alzada se haya interpuesto contra la desestimación por silencio administrativo de una solicitud por el transcurso del plazo, se entenderá estimado el mismo si, llegado el plazo de resolución, el órgano administrativo competente no dictase y notificase resolución expresa, siempre que no se refiera a las materias enumeradas en el párrafo anterior de este apartado.

2. La estimación por silencio administrativo tiene a todos los efectos la consideración de acto administrativo finalizador del procedimiento. La desestimación por silencio administrativo tiene los solos efectos de permitir a los interesados la interposición del recurso administrativo o contencioso-administrativo que resulte procedente.

3. La obligación de dictar resolución expresa a que se refiere el apartado primero del artículo 21 se sujetará al siguiente régimen:

a) En los casos de estimación por silencio administrativo, la resolución expresa posterior a la producción del acto sólo podrá dictarse de ser confirmatoria del mismo.

b) En los casos de desestimación por silencio administrativo, la resolución expresa posterior al vencimiento del plazo se adoptará por la Administración sin vinculación alguna al sentido del silencio.

```

### Versión A

```text

Qué significa que la Administración no responda a su solicitud

Explicación del artículo 24, «Silencio administrativo en procedimientos iniciados a solicitud del interesado»

Lo principal

Si usted ha presentado una solicitud y ha vencido el plazo máximo sin que la Administración le haya notificado una resolución expresa, se produce lo que la ley llama silencio administrativo. La resolución expresa es la decisión que la Administración dicta y le notifica. El artículo 24 no dice cuánto dura el plazo máximo.

El silencio tiene uno de estos dos sentidos.

- Por regla general, usted puede entender que su solicitud ha sido estimada, es decir, aceptada.
- En los casos que se enumeran más abajo, el silencio significa que su solicitud ha sido desestimada, es decir, rechazada. Esa desestimación le permite presentar un recurso.

En los dos casos la Administración sigue obligada a dictar una resolución expresa. Al final se explica qué puede decidir en ella.

El artículo 24 se aplica a los procedimientos que se inician con una solicitud de la persona interesada.

Cuándo se entiende que la solicitud ha sido estimada (apartado 1)

Si vence el plazo máximo sin que la Administración le haya notificado una resolución expresa, usted puede entender que su solicitud ha sido estimada por silencio administrativo. Si las personas interesadas son varias, todas pueden entenderlo así.

Esta regla no se aplica cuando establece lo contrario una norma con rango de ley, o una norma de Derecho de la Unión Europea o de Derecho internacional aplicable en España.

Cuando el procedimiento tiene por objeto el acceso a actividades o su ejercicio, hay un requisito más. La ley que disponga que el silencio significa desestimación debe fundarse en que existen razones imperiosas de interés general.

Cuándo el silencio significa que la solicitud ha sido desestimada (apartado 1)

El silencio significa desestimación en estos procedimientos.

- Los relativos al ejercicio del derecho de petición al que se refiere el artículo 29 de la Constitución.
- Aquellos en los que estimar la solicitud tendría como consecuencia que se transfirieran al solicitante o a terceros facultades relativas al dominio público o al servicio público.
- Los que impliquen el ejercicio de actividades que puedan dañar el medio ambiente.
- Los de responsabilidad patrimonial de las Administraciones Públicas.

El silencio también significa desestimación en los procedimientos de impugnación de actos y disposiciones y en los de revisión de oficio iniciados a solicitud de los interesados.

Hay una excepción para un procedimiento de impugnación, el recurso de alzada, que es un tipo de recurso administrativo. Supongamos que su solicitud ha sido desestimada por silencio administrativo al transcurrir el plazo y que usted ha presentado un recurso de alzada contra esa desestimación. Si llega el plazo de resolución del recurso y el órgano administrativo competente no ha dictado y notificado una resolución expresa, el recurso se entiende estimado. La excepción no vale si se trata de alguna de las materias de la lista de arriba, que son el derecho de petición, el dominio público o el servicio público, el medio ambiente y la responsabilidad patrimonial.

Qué efectos tiene el silencio (apartado 2)

Si su solicitud ha sido estimada por silencio administrativo, esa estimación se considera a todos los efectos un acto administrativo que pone fin al procedimiento.

Si su solicitud ha sido desestimada por silencio administrativo, esa desestimación tiene un solo efecto. Le permite presentar el recurso administrativo o el recurso contencioso-administrativo que corresponda. El recurso contencioso-administrativo se presenta ante los tribunales.

Qué puede decidir la Administración si resuelve después (apartado 3)

El silencio no libera a la Administración de la obligación de dictar una resolución expresa, a la que se refiere el apartado primero del artículo 21. Esa obligación sigue estas reglas.

- Si la solicitud ha sido estimada por silencio administrativo, la Administración solo puede dictar una resolución expresa posterior si confirma esa estimación.
- Si la solicitud ha sido desestimada por silencio administrativo, la Administración adopta la resolución expresa posterior al vencimiento del plazo sin vinculación alguna al sentido del silencio. Es decir, puede estimar la solicitud o desestimarla.

```

### Versión B

```text

Artículo 24. Qué significa que la Administración no responda a su solicitud (silencio administrativo en procedimientos iniciados a solicitud del interesado)

Lo esencial

Si usted presentó una solicitud y venció el plazo máximo sin que la Administración le notificara una resolución expresa, es decir, una respuesta formal, ese silencio tiene un significado legal. Por regla general equivale a un sí: usted puede entender que su solicitud ha sido estimada (aceptada). En algunos casos, que se enumeran más abajo, equivale a un no: la solicitud se entiende desestimada (rechazada), y eso le permite recurrir.

En los dos casos la Administración sigue obligada a dictar una resolución, aunque sea fuera de plazo.

Este artículo se aplica a los procedimientos que se inician porque el interesado los solicita. No indica cuánto dura el plazo máximo.

1. Cuándo el silencio equivale a un sí

Es la regla general. Vencido el plazo máximo sin que se haya notificado una resolución expresa, el interesado, o los interesados si son varios, tiene derecho a entender que su solicitud ha sido estimada por silencio administrativo.

La regla no se aplica cuando establece lo contrario alguna de estas normas:

- una norma con rango de ley,
- una norma del Derecho de la Unión Europea,
- una norma de Derecho internacional aplicable en España.

Esas leyes tienen un límite. Si el procedimiento trata del acceso a una actividad o de su ejercicio, la ley que disponga que el silencio equivale a un no debe fundarse en razones imperiosas de interés general.

2. Cuándo el silencio equivale a un no

Primer grupo. El silencio tiene efecto desestimatorio en estos procedimientos:

a) Los relativos al ejercicio del derecho de petición del artículo 29 de la Constitución.
b) Aquellos en los que aceptar la solicitud tendría como consecuencia transferir al solicitante o a terceros facultades relativas al dominio público o al servicio público.
c) Los que impliquen el ejercicio de actividades que puedan dañar el medio ambiente.
d) Los de responsabilidad patrimonial de las Administraciones Públicas, es decir, cuando se reclama a la Administración una indemnización por un daño.

Segundo grupo. El silencio también equivale a un no en estos procedimientos:

e) Los de impugnación de actos y disposiciones, es decir, cuando usted recurre una decisión o una norma de la Administración.
f) Los de revisión de oficio iniciados a solicitud de los interesados.

Una excepción dentro del segundo grupo. Suponga que su solicitud quedó desestimada por silencio al transcurrir el plazo y que usted presentó un recurso de alzada contra esa desestimación. Si llega el plazo para resolver el recurso y el órgano administrativo competente no dicta y notifica una resolución expresa, el recurso se entiende estimado. En otras palabras, el segundo silencio equivale a un sí. Esta excepción no vale si el asunto se refiere a alguna de las materias del primer grupo (letras a a d).

3. Qué efectos tiene el silencio y qué puede hacer usted

Si el silencio equivale a un sí. La estimación por silencio administrativo se considera, a todos los efectos, un acto administrativo que pone fin al procedimiento. Vale como una resolución que acepta su solicitud.

Si el silencio equivale a un no. La desestimación por silencio tiene un único efecto: le permite presentar el recurso que corresponda, sea un recurso administrativo (ante la propia Administración) o un recurso contencioso-administrativo (ante los tribunales).

4. Qué puede hacer la Administración después del silencio

La Administración sigue obligada a dictar una resolución expresa, como exige el apartado 1 del artículo 21. Lo que puede decir en esa resolución tardía depende del sentido del silencio:

- Si el silencio equivalió a un sí, la resolución posterior solo puede dictarse si confirma esa estimación. La Administración ya no puede responder que no.
- Si el silencio equivalió a un no, la resolución posterior al vencimiento del plazo no queda vinculada de ningún modo por el sentido del silencio. La Administración puede aceptar o rechazar su solicitud.

```

## Caso `es_decreto`

**Lector.** la persona responsable del sitio web de un organismo público uruguayo, que necesita saber qué le exige el decreto y en qué plazo. No es abogada.

### Material de partida (texto original)

```text

VISTO: lo dispuesto por el artículo 88 de la Ley N° 19.924, de 18 de diciembre de 2020;

RESULTANDO: I) que el citado artículo encomienda a la Agencia para el Desarrollo del Gobierno de Gestión Electrónica y la Sociedad de la Información y del Conocimiento (AGESIC), determinar la aplicación de las normas, requisitos y exigencias técnicas para asegurar la accesibilidad para contenidos web en el Estado, los Gobiernos Departamentales, los Entes Autónomos, los Servicios Descentralizados y las personas de derecho público no estatales y aquellos sectores específicos de la actividad privada que el Poder Ejecutivo determine;

II) que corresponde asimismo a AGESIC, asesorar en la materia a los organismos que así lo soliciten, ejercer el contralor de lo establecido en el artículo referido y procurar el reconocimiento público de aquellos que cumplan con las recomendaciones realizadas;

CONSIDERANDO: I) que las tecnologías de la información emergen como un factor coadyuvante para la integración social y el desarrollo en condiciones de igualdad de todas las personas, en especial aquellos en los sectores más vulnerables;

II) que dentro de los objetivos de AGESIC se encuentra impulsar el desarrollo de la Sociedad de la Información en Uruguay, con énfasis en la inclusión de la práctica digital de sus habitantes y el fortalecimiento de las habilidades de la sociedad en la utilización de las tecnologías;

ATENTO: a lo expuesto y a lo previsto en las disposiciones normativas citadas;

EL PRESIDENTE DE LA REPÚBLICA

actuando en Consejo de Ministros

DECRETA:

Artículo 1.

Se entenderá por accesibilidad digital, la posibilidad de que toda la información y contenidos disponibles a través de soluciones tecnológicas, independiente a su canal de implementación, ya sea tecnología web o móvil, en internet, intranets y/o cualquier tipo de redes informáticas, se hagan disponibles y utilizables por el usuario, mediante el uso de equipamiento adecuado, independientemente de su contexto y condiciones personales, contemplando especialmente a las personas con discapacidad.

Artículo 2.

A los efectos de asegurar la accesibilidad digital, el Estado, los Gobiernos Departamentales, los Entes Autónomos, los Servicios Descentralizados y las personas de derecho público no estatales, adoptarán las siguientes acciones:

a) cumplir, al implementar toda nueva solución tecnológica, con los requisitos mínimos que se anexan al presente Decreto, (*) así como sus correspondientes actualizaciones;

b) elaborar, para todas aquellas soluciones tecnológicas ya operativas un plan de mejora que contemple el diagnóstico de la situación actual y las acciones necesarias para cumplir con los requisitos mínimos referidos en el apartado anterior. Las entidades de la Administración Central deberán cumplir con la elaboración de dicho plan en el plazo de un año a contar de la publicación del presente Decreto, exhortándose a las restantes entidades a realizarlo en el plazo mencionado.

c) adoptar, en el marco del plan de mejora mencionado, una política de accesibilidad digital en base a las condiciones mínimas definidas por Agencia para el Desarrollo del Gobierno de Gestión Electrónica y la Sociedad de la Información y del Conocimiento. El Poder Ejecutivo podrá ampliar el ámbito subjetivo previsto en este artículo para incluir a sectores específicos de la actividad privada que se determinen oportunamente.

```

### Versión A

```text

Qué exige el decreto de accesibilidad digital y en qué plazo

Lo principal

Para asegurar la accesibilidad digital, el decreto exige tres acciones a las entidades que se enumeran más abajo. Tienen que cumplir los requisitos mínimos del anexo del decreto en toda solución tecnológica nueva, elaborar un plan de mejora para las soluciones tecnológicas que ya están operativas y adoptar una política de accesibilidad digital.

El decreto fija un plazo para elaborar el plan de mejora. Es de un año a contar de la publicación del decreto. Ese plazo es obligatorio para las entidades de la Administración Central. A las demás entidades el decreto las exhorta a elaborar el plan en ese mismo plazo.

A quién obliga

El artículo 2 obliga a estas entidades.

- El Estado.
- Los gobiernos departamentales.
- Los entes autónomos.
- Los servicios descentralizados.
- Las personas de derecho público no estatales.

El Poder Ejecutivo puede ampliar este alcance para incluir a los sectores específicos de la actividad privada que se determinen oportunamente.

Qué tiene que hacer cada entidad

Las dos primeras acciones se refieren a soluciones tecnológicas. Según el artículo 1, que se explica más abajo, una solución tecnológica puede ser de tecnología web o móvil. Por eso alcanzan al sitio web de su organismo.

1. Cumplir los requisitos mínimos en las soluciones nuevas. Al implementar toda solución tecnológica nueva, la entidad tiene que cumplir los requisitos mínimos anexos al decreto y sus correspondientes actualizaciones.

2. Elaborar un plan de mejora para las soluciones que ya están operativas. El plan abarca todas las soluciones tecnológicas ya operativas. Tiene que contemplar el diagnóstico de la situación actual y las acciones necesarias para cumplir los requisitos mínimos del punto anterior. Las entidades de la Administración Central deben elaborar el plan en el plazo de un año a contar de la publicación del decreto. A las demás entidades el decreto las exhorta a elaborarlo en ese mismo plazo.

3. Adoptar una política de accesibilidad digital. La entidad la adopta en el marco del plan de mejora, en base a las condiciones mínimas definidas por Agesic.

Qué entiende el decreto por accesibilidad digital

El artículo 1 entiende por accesibilidad digital la posibilidad de que el usuario tenga disponibles y pueda utilizar toda la información y los contenidos que se ofrecen a través de soluciones tecnológicas. La definición trae estas precisiones.

- Vale para cualquier canal de implementación, ya sea tecnología web o móvil.
- Vale en internet, en intranets o en cualquier tipo de red informática.
- Supone que el usuario usa equipamiento adecuado.
- Vale cualquiera sea el contexto y las condiciones personales del usuario, y contempla especialmente a las personas con discapacidad.

Qué papel tiene Agesic

Agesic es la Agencia para el Desarrollo del Gobierno de Gestión Electrónica y la Sociedad de la Información y del Conocimiento. El decreto parte de lo dispuesto por el artículo 88 de la Ley N° 19.924, de 18 de diciembre de 2020. Ese artículo le encomienda a Agesic determinar la aplicación de las normas, los requisitos y las exigencias técnicas para asegurar la accesibilidad para contenidos web. El encargo abarca al Estado, los gobiernos departamentales, los entes autónomos, los servicios descentralizados y las personas de derecho público no estatales, y también a aquellos sectores específicos de la actividad privada que el Poder Ejecutivo determine.

A Agesic le corresponden además estas tareas.

- Asesorar en la materia a los organismos que lo soliciten.
- Ejercer el contralor de lo establecido en ese artículo.
- Procurar el reconocimiento público de los organismos que cumplan con las recomendaciones realizadas.

Por qué se dictó el decreto

El decreto se funda en estas consideraciones.

- Las tecnologías de la información surgen como un factor que contribuye a la integración social y al desarrollo en condiciones de igualdad de todas las personas, en especial de quienes están en los sectores más vulnerables.
- Entre los objetivos de Agesic está impulsar el desarrollo de la Sociedad de la Información en Uruguay, con énfasis en la inclusión de la práctica digital de sus habitantes y en el fortalecimiento de las habilidades de la sociedad para utilizar las tecnologías.

Por lo expuesto y por lo previsto en las normas citadas, el presidente de la República, actuando en Consejo de Ministros, dictó el decreto.

```

### Versión B

```text

Decreto sobre accesibilidad digital: qué le exige a su organismo y en qué plazo

Lo esencial

El decreto le exige tres cosas a su organismo:

1. Que toda solución tecnológica nueva cumpla, al implementarse, los requisitos mínimos de accesibilidad anexos al decreto y sus actualizaciones.
2. Que elabore un plan de mejora para las soluciones tecnológicas que ya están en funcionamiento.
3. Que adopte, dentro de ese plan, una política de accesibilidad digital.

El único plazo que fija es el del plan de mejora: un año contado desde la publicación del decreto. Ese plazo es obligatorio para las entidades de la Administración Central. A las demás entidades el decreto las exhorta a elaborar el plan en ese mismo plazo.

A quién obliga

- El Estado.
- Los Gobiernos Departamentales.
- Los Entes Autónomos.
- Los Servicios Descentralizados.
- Las personas de derecho público no estatales.

El Poder Ejecutivo podrá ampliar esta lista para incluir a sectores específicos de la actividad privada, que se determinarán oportunamente.

Qué abarca: no solo el sitio web

El decreto define la accesibilidad digital (artículo 1) como la posibilidad de que toda la información y los contenidos disponibles a través de soluciones tecnológicas estén disponibles y sean utilizables por el usuario, mediante el uso de equipamiento adecuado, independientemente de su contexto y de sus condiciones personales. Contempla especialmente a las personas con discapacidad.

La definición alcanza a las soluciones tecnológicas cualquiera sea su canal de implementación, sea tecnología web o móvil, y estén en internet, en intranets o en cualquier tipo de redes informáticas.

Las tres obligaciones en detalle (artículo 2)

Las tres tienen por finalidad asegurar la accesibilidad digital.

a) Soluciones nuevas. Al implementar toda nueva solución tecnológica, su organismo debe cumplir los requisitos mínimos que figuran en el anexo del decreto, así como sus correspondientes actualizaciones. Este texto no reproduce el anexo.

b) Soluciones ya operativas. Para todas ellas debe elaborar un plan de mejora que incluya dos cosas:
- el diagnóstico de la situación actual,
- las acciones necesarias para cumplir los requisitos mínimos del punto anterior.

Plazo: las entidades de la Administración Central deberán tener elaborado el plan en un año a contar de la publicación del decreto. A las restantes entidades se las exhorta a hacerlo en ese mismo plazo.

c) Política de accesibilidad digital. En el marco del plan de mejora, su organismo debe adoptar una política de accesibilidad digital basada en las condiciones mínimas que defina la Agencia para el Desarrollo del Gobierno de Gestión Electrónica y la Sociedad de la Información y del Conocimiento (AGESIC).

Qué papel tiene AGESIC

El artículo 88 de la Ley N° 19.924, de 18 de diciembre de 2020, le encomienda a AGESIC:

- Determinar la aplicación de las normas, los requisitos y las exigencias técnicas para asegurar la accesibilidad de los contenidos web en el Estado, los Gobiernos Departamentales, los Entes Autónomos, los Servicios Descentralizados, las personas de derecho público no estatales y los sectores específicos de la actividad privada que el Poder Ejecutivo determine.
- Asesorar en la materia a los organismos que lo soliciten. Su organismo puede pedirle ese asesoramiento.
- Controlar el cumplimiento de lo que establece ese artículo.
- Procurar el reconocimiento público de quienes cumplan las recomendaciones realizadas.

En qué se funda el decreto

El decreto se dicta en vista del artículo 88 de la Ley N° 19.924, que asigna a AGESIC las tareas descritas arriba. Además considera dos razones:

- Las tecnologías de la información surgen como un factor que contribuye a la integración social y al desarrollo en condiciones de igualdad de todas las personas, en especial de quienes pertenecen a los sectores más vulnerables.
- Entre los objetivos de AGESIC está impulsar el desarrollo de la Sociedad de la Información en Uruguay, con énfasis en la inclusión de la práctica digital de sus habitantes y en el fortalecimiento de las habilidades de la sociedad para utilizar las tecnologías.

Atento a lo expuesto y a lo previsto en las normas citadas, lo decreta el Presidente de la República, actuando en Consejo de Ministros.

```

## Caso `es_tecnico`

**Lector.** una programadora que sabe Python pero nunca usó asyncio y lee la documentación en español.

### Material de partida (texto original)

```text

## Corrutinas¶

Source code: Lib/asyncio/coroutines.py

Coroutines declarado con la sintaxis async/await es la forma preferida de escribir aplicaciones asyncio. Por ejemplo, el siguiente fragmento de código imprime «hola», espera 1 segundo y luego imprime «mundo»:

>>> import asyncio

>>> async def main():
... print('hello')
... await asyncio.sleep(1)
... print('world')

>>> asyncio.run(main())
hello
world

Tenga en cuenta que simplemente llamando a una corrutina no programará para que se ejecute:

>>> main()
<coroutine object main at 0x1053bb7c8>

Para ejecutar realmente una corutina, asyncio proporciona los siguientes mecanismos:

- 
La función asyncio.run() para ejecutar la función de punto de entrada de nivel superior «main()» (consulte el ejemplo anterior.)

- 
Esperando en una corrutina. El siguiente fragmento de código imprimirá «hola» después de esperar 1 segundo y luego imprimirá «mundo» después de esperar otros 2 segundos:

import asyncio
import time

async def say_after(delay, what):
 await asyncio.sleep(delay)
 print(what)

async def main():
 print(f"started at {time.strftime('%X')}")

await say_after(1, 'hello')
 await say_after(2, 'world')

print(f"finished at {time.strftime('%X')}")

asyncio.run(main())

Salida esperada:

started at 17:13:52
hello
world
finished at 17:13:55

- 
La función asyncio.create_task() para ejecutar corrutinas concurrentemente como asyncio Tasks.

Modifiquemos el ejemplo anterior y ejecutemos dos corrutinas say_after concurrentemente:

async def main():
 task1 = asyncio.create_task(
 say_after(1, 'hello'))

task2 = asyncio.create_task(
 say_after(2, 'world'))

print(f"started at {time.strftime('%X')}")

# Wait until both tasks are completed (should take
 # around 2 seconds.)
 await task1
 await task2

print(f"finished at {time.strftime('%X')}")

Tenga en cuenta que la salida esperada ahora muestra que el fragmento de código se ejecuta 1 segundo más rápido que antes:

started at 17:14:32
hello
world
finished at 17:14:34

- 
La clase asyncio.TaskGroup proporciona una alternativa más moderna a create_task(). Usando esta API, el último ejemplo se convierte en:

async def main():
 async with asyncio.TaskGroup() as tg:
 task1 = tg.create_task(
 say_after(1, 'hello'))

task2 = tg.create_task(
 say_after(2, 'world'))

print(f"started at {time.strftime('%X')}")

# The await is implicit when the context manager exits.

print(f"finished at {time.strftime('%X')}")

El tiempo y la salida deben ser los mismos que para la versión anterior.

Added in version 3.11: asyncio.TaskGroup.

## Esperables¶

Decimos que un objeto es un objeto esperable si se puede utilizar en una expresión await. Muchas API de asyncio están diseñadas para aceptar los valores esperables.

Hay tres tipos principales de objetos esperables: corrutinas, Tareas y Futures.

```

### Versión A

```text

## Corrutinas

Código fuente: Lib/asyncio/coroutines.py

La forma preferida de escribir aplicaciones asyncio es con corrutinas declaradas con la sintaxis async/await. Por ejemplo, el siguiente fragmento de código declara una corrutina, main(), que imprime «hello», espera 1 segundo y luego imprime «world».

    >>> import asyncio

    >>> async def main():
    ...     print('hello')
    ...     await asyncio.sleep(1)
    ...     print('world')

    >>> asyncio.run(main())
    hello
    world

Llamar a una corrutina, sin más, no hace que quede programada para ejecutarse. La llamada solo devuelve un objeto corrutina.

    >>> main()
    <coroutine object main at 0x1053bb7c8>

Para ejecutar realmente una corrutina, asyncio proporciona los siguientes mecanismos. Cada uno se explica abajo.

- La función asyncio.run(), para ejecutar la función de punto de entrada.
- La expresión await, para esperar una corrutina.
- La función asyncio.create_task(), para ejecutar corrutinas de forma concurrente.
- La clase asyncio.TaskGroup, una alternativa más moderna a create_task().

### asyncio.run()

La función asyncio.run() ejecuta la función de punto de entrada de nivel superior, que en el primer ejemplo es main().

### await

Otra forma de ejecutar una corrutina es esperarla con await. El siguiente fragmento de código imprime «hello» después de esperar 1 segundo y luego imprime «world» después de esperar otros 2 segundos.

    import asyncio
    import time

    async def say_after(delay, what):
        await asyncio.sleep(delay)
        print(what)

    async def main():
        print(f"started at {time.strftime('%X')}")

        await say_after(1, 'hello')
        await say_after(2, 'world')

        print(f"finished at {time.strftime('%X')}")

    asyncio.run(main())

Esta es la salida esperada.

    started at 17:13:52
    hello
    world
    finished at 17:13:55

### asyncio.create_task()

La función asyncio.create_task() ejecuta corrutinas de forma concurrente, como tareas de asyncio (Tasks).

Modifiquemos el ejemplo anterior para ejecutar dos corrutinas say_after de forma concurrente.

    async def main():
        task1 = asyncio.create_task(
            say_after(1, 'hello'))

        task2 = asyncio.create_task(
            say_after(2, 'world'))

        print(f"started at {time.strftime('%X')}")

        # Wait until both tasks are completed (should take
        # around 2 seconds.)
        await task1
        await task2

        print(f"finished at {time.strftime('%X')}")

El comentario del código dice que se espera hasta que las dos tareas terminen y que eso debería tardar unos 2 segundos. La salida esperada muestra que el fragmento de código ahora se ejecuta 1 segundo más rápido que antes.

    started at 17:14:32
    hello
    world
    finished at 17:14:34

### asyncio.TaskGroup

La clase asyncio.TaskGroup proporciona una alternativa más moderna a create_task(). Con esta API, el último ejemplo queda así.

    async def main():
        async with asyncio.TaskGroup() as tg:
            task1 = tg.create_task(
                say_after(1, 'hello'))

            task2 = tg.create_task(
                say_after(2, 'world'))

            print(f"started at {time.strftime('%X')}")

        # The await is implicit when the context manager exits.

        print(f"finished at {time.strftime('%X')}")

Como dice el comentario del código, el await es implícito cuando termina el gestor de contexto, es decir, al salir del bloque async with. El tiempo y la salida deben ser los mismos que en la versión anterior.

asyncio.TaskGroup se agregó en la versión 3.11.

## Esperables

Decimos que un objeto es esperable (awaitable, en inglés) si se puede utilizar en una expresión await. Muchas API de asyncio están diseñadas para aceptar esperables.

Hay tres tipos principales de objetos esperables, que son las corrutinas, las tareas (Tasks) y los Futures.

```

### Versión B

```text

## Corrutinas

Código fuente: Lib/asyncio/coroutines.py

La forma preferida de escribir aplicaciones con asyncio es usar corrutinas declaradas con la sintaxis async/await. Una corrutina se declara con `async def`. Dentro de ella, `await` espera a que termine otra operación antes de seguir.

Por ejemplo, este fragmento imprime `hello`, espera 1 segundo y después imprime `world`:

```
>>> import asyncio

>>> async def main():
...     print('hello')
...     await asyncio.sleep(1)
...     print('world')

>>> asyncio.run(main())
hello
world
```

Llamar a una corrutina no la ejecuta ni la programa para que se ejecute. La llamada solo devuelve un objeto corrutina:

```
>>> main()
<coroutine object main at 0x1053bb7c8>
```

Para ejecutar realmente una corrutina, asyncio ofrece los siguientes mecanismos.

### 1. La función asyncio.run()

`asyncio.run()` ejecuta la función que sirve de punto de entrada de nivel superior del programa, `main()` en el ejemplo anterior.

### 2. Esperar una corrutina con await

Dentro de una corrutina, `await` ejecuta otra corrutina y espera a que termine. El siguiente fragmento espera 1 segundo e imprime `hello`, y después espera otros 2 segundos e imprime `world`:

```
import asyncio
import time

async def say_after(delay, what):
    await asyncio.sleep(delay)
    print(what)

async def main():
    print(f"started at {time.strftime('%X')}")

    await say_after(1, 'hello')
    await say_after(2, 'world')

    print(f"finished at {time.strftime('%X')}")

asyncio.run(main())
```

Salida esperada:

```
started at 17:13:52
hello
world
finished at 17:13:55
```

Las dos llamadas se ejecutan una después de la otra, por eso el programa tarda 3 segundos en total.

### 3. La función asyncio.create_task()

`asyncio.create_task()` ejecuta corrutinas de forma concurrente, como tareas de asyncio (objetos `Task`).

Modifiquemos el ejemplo anterior para ejecutar las dos corrutinas `say_after` de forma concurrente:

```
async def main():
    task1 = asyncio.create_task(
        say_after(1, 'hello'))

    task2 = asyncio.create_task(
        say_after(2, 'world'))

    print(f"started at {time.strftime('%X')}")

    # Espera a que terminen las dos tareas (debería
    # tardar unos 2 segundos).
    await task1
    await task2

    print(f"finished at {time.strftime('%X')}")
```

La salida esperada muestra que ahora el fragmento se ejecuta 1 segundo más rápido que antes:

```
started at 17:14:32
hello
world
finished at 17:14:34
```

### Una alternativa más moderna: asyncio.TaskGroup

La clase `asyncio.TaskGroup` ofrece una alternativa más moderna a `create_task()`. Con esta API, el último ejemplo queda así:

```
async def main():
    async with asyncio.TaskGroup() as tg:
        task1 = tg.create_task(
            say_after(1, 'hello'))

        task2 = tg.create_task(
            say_after(2, 'world'))

        print(f"started at {time.strftime('%X')}")

    # El await es implícito: ocurre al salir del gestor de contexto.

    print(f"finished at {time.strftime('%X')}")
```

El tiempo y la salida deben ser los mismos que en la versión anterior.

Nuevo en la versión 3.11: `asyncio.TaskGroup`.

## Esperables

Decimos que un objeto es esperable si se puede usar en una expresión `await`. Muchas API de asyncio están diseñadas para aceptar esperables.

Hay tres tipos principales de objetos esperables: corrutinas, tareas (`Task`) y futuros (`Future`).

```

## Caso `es_correo`

**Lector.** Laura Méndez, encargada de compras de una cooperativa que es clienta. Tiene que decidir qué hacer con su pedido.

### Material de partida (notas)

```text

Notas para un correo a una clienta (Laura Méndez, compras de la Cooperativa Agraria del Este)
- pedido 4471, 120 sensores de humedad modelo SH-20, lo hizo el 2 de octubre
- prometimos entregar el 30 de octubre. no llegamos
- motivo: el proveedor de las placas (Taiwán) nos mandó un lote con falla, 3 de cada 10 placas no pasaban la prueba de calibración. lo devolvimos entero
- lote nuevo sale de fábrica el 18 de noviembre, tarda entre 10 y 14 días en llegar a Montevideo, después 4 días hábiles nuestros de armado y prueba
- o sea entrega entre el 4 y el 10 de diciembre si aduana no demora. aduana en diciembre a veces suma hasta una semana
- opción: tenemos 45 unidades del SH-20 en stock que sí pasaron la prueba. se las podemos mandar ya (llegan en 48 hs) y el resto después
- si elige la entrega parcial no le cobramos el segundo envío
- descuento del 8 % sobre el total del pedido por la demora, en cualquier caso. total original USD 9.600
- si prefiere cancelar le devolvemos la seña (USD 2.880) en 5 días hábiles
- necesitamos que nos conteste antes del viernes 14 de noviembre para reservarle las 45 unidades, después no las podemos garantizar
- contacto: Martín Sosa, 2900 1234 int. 15

```

### Versión A

```text

Asunto: Pedido 4471, nueva fecha de entrega y sus opciones

Estimada Laura:

Le habíamos prometido su pedido 4471, de 120 sensores de humedad SH-20, para el 30 de octubre y no cumplimos. Le pedimos disculpas. Podemos entregárselo completo entre el 4 y el 10 de diciembre, si la aduana no demora, o adelantarle una parte ahora. Necesitamos su respuesta antes del viernes 14 de noviembre.

El atraso se debe a las placas de los sensores. Nuestro proveedor de Taiwán nos mandó un lote con falla. De cada 10 placas, 3 no pasaban la prueba de calibración, y devolvimos el lote entero. El lote nuevo sale de fábrica el 18 de noviembre.

Usted puede elegir entre tres opciones.

1. Recibir 45 sensores ahora y los otros 75 en diciembre. Tenemos en stock 45 sensores SH-20 que sí pasaron la prueba de calibración. Se los podemos enviar ya y le llegan en 48 horas. Los 75 restantes se los entregamos entre el 4 y el 10 de diciembre, y no le cobramos el segundo envío.
2. Esperar el pedido completo. Le entregamos los 120 sensores entre el 4 y el 10 de diciembre.
3. Cancelar el pedido. Le devolvemos la seña de USD 2.880 en 5 días hábiles.

Si elige la opción 1 o la 2, le descontamos un 8 % del total del pedido por la demora. El total baja de USD 9.600 a USD 8.832.

Las fechas de diciembre valen si la aduana no demora. En diciembre la aduana a veces demora hasta una semana más.

Le pedimos la respuesta antes del viernes 14 de noviembre para poder reservarle los 45 sensores en stock. Después de esa fecha no podemos garantizárselos. Puede responder este correo o llamarme al 2900 1234, interno 15.

Martín Sosa

```

### Versión B

```text

Asunto: Pedido 4471, nueva fecha de entrega y opciones

Estimada Laura:

No cumplimos con la entrega del pedido 4471 (120 sensores de humedad SH-20), que le habíamos prometido para el 30 de octubre. Le pido disculpas por la demora.

Necesitamos que nos diga antes del viernes 14 de noviembre cómo prefiere seguir. Las opciones son tres.

1. Entrega parcial ahora y el resto en diciembre. Tenemos 45 unidades en stock que ya pasaron la prueba de calibración. Se las enviamos en cuanto nos confirme y le llegan en 48 horas. Las 75 restantes le llegan entre el 4 y el 10 de diciembre. El segundo envío no se lo cobramos.

2. Entrega completa en diciembre. Recibe las 120 unidades juntas entre el 4 y el 10 de diciembre.

3. Cancelación. Le devolvemos la seña de USD 2.880 en 5 días hábiles.

En las opciones 1 y 2 le descontamos un 8 % del total por la demora, con lo que el pedido pasa de USD 9.600 a USD 8.832.

Las fechas de diciembre dependen de la aduana, que en ese mes a veces suma hasta una semana. En ese caso la entrega podría correrse hasta el 17 de diciembre.

El plazo del viernes 14 se debe a las 45 unidades en stock. Se las reservamos hasta ese día y después no podemos garantizarlas.

El atraso se originó en las placas. El proveedor nos mandó un lote con falla, en el que 3 de cada 10 placas no pasaban la prueba de calibración, y lo devolvimos entero. El lote nuevo sale de fábrica el 18 de noviembre, tarda entre 10 y 14 días en llegar a Montevideo y después necesitamos 4 días hábiles para armar y probar los sensores.

Puede responderme a este correo o llamarme al 2900 1234, interno 15.

Saludos,
Martín Sosa

```

## Caso `es_informe`

**Lector.** la dirección de un instituto de investigación, que tiene que aprobar o no una medida. No conoce los detalles técnicos del clúster.

### Material de partida (notas)

```text

Notas para un resumen a la dirección del instituto sobre la encuesta de uso del clúster de cómputo
- encuesta abierta del 1 al 15 de septiembre, contestaron 64 de 110 usuarios con cuenta activa
- 41 de 64 dicen que esperan más de 24 horas en la cola de GPU al menos una vez por semana
- la espera mediana que reportan es 9 horas, pero entre los de doctorado es 20 horas (23 respuestas de doctorado)
- 70 % del tiempo de GPU lo usan 6 usuarios, dato del log del planificador, no de la encuesta
- 38 de 64 no sabían que existe la cola nocturna de baja prioridad, que casi no tiene espera
- 12 personas contestaron que dejaron de usar el clúster y pagan nube con fondos del proyecto. gasto estimado por ellos mismos, entre 150 y 900 dólares por mes cada uno
- pedidos más repetidos: límite de GPU por usuario (29 menciones), documentación de las colas (22), más GPU (19)
- ojo: los que contestan son probablemente los más disconformes, la encuesta era voluntaria
- propuesta del equipo técnico: límite de 2 GPU simultáneas por usuario en horario diurno (8 a 20) durante un trimestre de prueba, sin límite de noche. y una página de una carilla explicando las colas
- no proponemos comprar GPU ahora: sin el límite no se sabe cuánta demanda real hay
- necesitamos que la dirección apruebe el límite antes del 1 de diciembre para aplicarlo en enero

```

### Versión A

```text

Encuesta de uso del clúster de cómputo
Resumen para la dirección

Lo que pedimos

Pedimos a la dirección que apruebe un límite de 2 GPU simultáneas por usuario en el clúster de cómputo. Necesitamos la aprobación antes del 1 de diciembre para aplicar el límite en enero.

Las GPU son procesadores del clúster que comparten todos los usuarios. Quien quiere usar una envía su trabajo a una cola y espera turno. Con el límite, ningún usuario podría usar más de 2 GPU a la vez en horario diurno, de 8 a 20 horas. De noche no habría límite. El límite regiría durante un trimestre de prueba.

Por qué lo pedimos

Seis usuarios ocupan el 70 % del tiempo de GPU. El dato sale del registro del planificador, el programa que asigna los turnos, y no de la encuesta.

La encuesta estuvo abierta del 1 al 15 de septiembre y la contestaron 64 de los 110 usuarios con cuenta activa. Era voluntaria y es probable que hayan contestado los más disconformes. Conviene leer sus cifras con esa reserva.

- Esperas largas. De los 64, 41 dicen que al menos una vez por semana esperan más de 24 horas en la cola de GPU. La espera mediana que declaran es de 9 horas. Entre quienes hacen el doctorado, que dieron 23 respuestas, es de 20 horas.
- Gasto en la nube. Hay 12 personas que contestaron que dejaron de usar el clúster y pagan cómputo en la nube con fondos de su proyecto. Ellas mismas estiman ese gasto entre 150 y 900 dólares por mes cada una.
- Una cola que más de la mitad no conocía. De los 64, 38 no sabían que existe la cola nocturna de baja prioridad, que casi no tiene espera.
- Lo que más piden. Un límite de GPU por usuario (29 menciones), documentación de las colas (22) y más GPU (19).

Qué más proponemos y qué no

Junto con el límite proponemos publicar una página de una carilla que explique las colas.

No proponemos comprar GPU ahora. Sin el límite no se sabe cuánta demanda real hay, y el trimestre de prueba permitiría medirla.

```

### Versión B

```text

Encuesta de uso del clúster de cómputo: resumen y medida que requiere aprobación

Del equipo técnico a la dirección

Pedimos a la dirección que apruebe, antes del 1 de diciembre, un límite de 2 GPU simultáneas por usuario en horario diurno, de 8 a 20, durante un trimestre de prueba que empezaría en enero. De noche no habría límite. La medida se acompaña con una página de una carilla que explica a los usuarios cómo funcionan las colas del clúster.

Las GPU son los procesadores gráficos del clúster. Cuando están todas ocupadas, los trabajos nuevos esperan en una cola hasta que se libera una.

El problema

Pocos usuarios concentran las GPU y el resto espera. Según el registro del planificador, el programa que reparte los equipos entre los trabajos, 6 usuarios ocupan el 70 % del tiempo de GPU. El clúster tiene 110 usuarios con cuenta activa.

En la encuesta, 41 de las 64 personas que contestaron dijeron que al menos una vez por semana esperan más de 24 horas en la cola de GPU. La espera mediana que declaran es de 9 horas. Entre quienes hacen el doctorado, que dieron 23 de las respuestas, es de 20 horas.

La espera ya tiene un costo en dinero. 12 personas contestaron que dejaron de usar el clúster y contratan cómputo en la nube con fondos de sus proyectos. Según sus propias estimaciones gastan entre 150 y 900 dólares por mes cada una, es decir, entre 1.800 y 10.800 dólares por mes en conjunto.

Por qué esta medida

El límite de GPU por usuario fue el pedido más repetido en la encuesta, con 29 menciones. Le siguieron la documentación de las colas, con 22, y la compra de más GPU, con 19.

El límite rige solo de día porque de noche hay capacidad sin usar. Existe una cola nocturna de baja prioridad que casi no tiene espera, y 38 de las 64 personas no sabían que existe. La página explicativa apunta a eso.

No proponemos comprar GPU ahora. Mientras unos pocos usuarios ocupen la mayor parte del tiempo, no se puede saber cuánta demanda real hay. El trimestre de prueba permitiría medirla y decidir la compra con ese dato.

Alcance de los datos

La encuesta estuvo abierta del 1 al 15 de septiembre y la contestaron 64 de los 110 usuarios con cuenta activa. Era voluntaria, así que es probable que hayan respondido los más disconformes y que las cifras de espera sean peores que las del conjunto de los usuarios. El dato de los 6 usuarios no tiene ese problema, porque sale del registro del planificador y no de la encuesta.

Plazo

Para aplicar el límite en enero necesitamos la aprobación antes del 1 de diciembre.

```

## Caso `es_instrucciones`

**Lector.** los vecinos de un edificio de apartamentos en Montevideo, de todas las edades.

### Material de partida (notas)

```text

Notas para explicarle a los vecinos del edificio cómo funciona la nueva recolección de residuos
- arranca el lunes 1 de diciembre
- tres contenedores nuevos en el garaje, al lado del portón: verde (orgánicos), amarillo (reciclables secos: plástico, cartón, papel, latas, vidrio), gris (el resto)
- lo orgánico va en bolsa compostable. las da la intendencia gratis, 30 por mes por apartamento, se retiran en portería con el número de apartamento. bolsa de nylon común NO en el verde
- reciclables: limpios y secos, sin bolsa o en bolsa transparente. el cartón desarmado
- vidrio roto: envuelto en papel y al gris, no al amarillo, por los recolectores
- pilas, medicamentos y aceite de cocina no van en ninguno. hay una caja en portería para pilas. aceite usado en botella cerrada, se deja en portería los primeros lunes de cada mes
- camión pasa: orgánicos lunes, miércoles y viernes. reciclables martes. resto jueves y sábado. todo a las 7 de la mañana
- sacar la basura al contenedor entre las 20 y las 23 del día anterior, no antes por el olor
- si un contenedor amarillo tiene residuos mezclados el camión no lo levanta y la intendencia multa al edificio, 2 UR la primera vez y 5 UR si se repite en el mismo año
- el ducto de residuos de cada piso se clausura el 30 de noviembre
- dudas: administración, 099 123 456, de lunes a viernes de 9 a 17

```

### Versión A

```text

Nueva recolección de residuos desde el lunes 1 de diciembre

Desde el lunes 1 de diciembre los residuos se separan en tres contenedores nuevos. Están en el garaje, al lado del portón. El ducto de residuos de cada piso se clausura el 30 de noviembre.

Qué va en cada contenedor

Verde. Residuos orgánicos.
Van en bolsa compostable. No usen bolsas de nylon comunes en el contenedor verde. La Intendencia da las bolsas compostables gratis, 30 por mes por apartamento. Retírenlas en portería diciendo su número de apartamento.

Amarillo. Reciclables secos, que son plástico, cartón, papel, latas y vidrio.
Tienen que estar limpios y secos. Van sueltos o en bolsa transparente. El cartón va desarmado.
El vidrio roto no va en el amarillo. Envuélvanlo en papel y tírenlo en el gris, para que los recolectores no se lastimen.

Gris. El resto de los residuos.
También va acá el vidrio roto, envuelto en papel.

Pilas, aceite de cocina y medicamentos no van en ningún contenedor

- Pilas. Déjenlas en la caja que hay en portería.
- Aceite de cocina usado. Pónganlo en una botella cerrada y déjenlo en portería el primer lunes de cada mes.
- Medicamentos. Pregunten a la administración dónde entregarlos.

Cuándo bajar los residuos

Bajen los residuos al contenedor la noche anterior a que pase el camión, entre las 20 y las 23. Antes de las 20 no, por el olor. El camión pasa siempre a las 7 de la mañana.

- Verde. Bajen los orgánicos domingo, martes y jueves de noche. El camión pasa lunes, miércoles y viernes.
- Amarillo. Bajen los reciclables el lunes de noche. El camión pasa el martes.
- Gris. Bajen el resto miércoles y viernes de noche. El camión pasa jueves y sábado.

Multa si el contenedor amarillo tiene residuos mezclados

Si el contenedor amarillo tiene residuos mezclados, el camión no lo levanta y la Intendencia multa al edificio. La multa es de 2 unidades reajustables (UR) la primera vez y de 5 UR si se repite en el mismo año.

A quién preguntar

Por dudas, llamen a la administración al 099 123 456, de lunes a viernes de 9 a 17.

```

### Versión B

```text

NUEVA RECOLECCIÓN DE RESIDUOS
Empieza el lunes 1 de diciembre

Estimados vecinos:

Desde el lunes 1 de diciembre los residuos se separan en tres contenedores nuevos, que están en el garaje, al lado del portón.

El ducto de residuos de cada piso se clausura el 30 de noviembre. Desde ese día no se puede usar.


QUÉ VA EN CADA CONTENEDOR

VERDE. Residuos orgánicos, como los restos de comida.
- Siempre en bolsa compostable. No usen bolsas de nylon comunes en este contenedor.
- Las bolsas compostables las da la Intendencia gratis, 30 por mes para cada apartamento. Se retiran en portería diciendo el número de apartamento.

AMARILLO. Reciclables secos: plástico, cartón, papel, latas y vidrio.
- Tienen que estar limpios y secos.
- Van sueltos o en bolsa transparente.
- El cartón va desarmado.

GRIS. Todo lo demás.
- El vidrio roto va acá y no en el amarillo. Envuélvanlo en papel, para que los recolectores no se corten.


LO QUE NO VA EN NINGÚN CONTENEDOR

- Pilas. Hay una caja en portería para dejarlas.
- Aceite de cocina usado. Se deja en portería, en una botella cerrada, el primer lunes de cada mes.
- Medicamentos. Si tienen para descartar, consulten a la administración.


CUÁNDO BAJAR LOS RESIDUOS

El camión pasa a las 7 de la mañana. Bajen los residuos al contenedor la noche anterior, entre las 20 y las 23. No antes, para evitar el olor.

- Domingo, martes y jueves de noche: orgánicos (verde). El camión pasa lunes, miércoles y viernes.
- Lunes de noche: reciclables (amarillo). El camión pasa los martes.
- Miércoles y viernes de noche: el resto (gris). El camión pasa jueves y sábado.


CUIDADO CON EL CONTENEDOR AMARILLO

Si el contenedor amarillo tiene residuos mezclados, el camión no lo levanta y la Intendencia multa al edificio. La multa es de 2 UR la primera vez y de 5 UR si se repite en el mismo año.


DUDAS

Administración, 099 123 456, de lunes a viernes de 9 a 17.

La administración

```

## Case `en_legal`

**Reader.** a software developer who distributes a program under the GPL version 3 and wants to know which terms they may add to their own code and what happens to terms they may not add. Not a lawyer.

### Source material (original text)

```text

7. Additional Terms.

"Additional permissions" are terms that supplement the terms of this
License by making exceptions from one or more of its conditions.
Additional permissions that are applicable to the entire Program shall
be treated as though they were included in this License, to the extent
that they are valid under applicable law.  If additional permissions
apply only to part of the Program, that part may be used separately
under those permissions, but the entire Program remains governed by
this License without regard to the additional permissions.

When you convey a copy of a covered work, you may at your option
remove any additional permissions from that copy, or from any part of
it.  (Additional permissions may be written to require their own
removal in certain cases when you modify the work.)  You may place
additional permissions on material, added by you to a covered work,
for which you have or can give appropriate copyright permission.

Notwithstanding any other provision of this License, for material you
add to a covered work, you may (if authorized by the copyright holders of
that material) supplement the terms of this License with terms:

a) Disclaiming warranty or limiting liability differently from the
    terms of sections 15 and 16 of this License; or

b) Requiring preservation of specified reasonable legal notices or
    author attributions in that material or in the Appropriate Legal
    Notices displayed by works containing it; or

c) Prohibiting misrepresentation of the origin of that material, or
    requiring that modified versions of such material be marked in
    reasonable ways as different from the original version; or

d) Limiting the use for publicity purposes of names of licensors or
    authors of the material; or

e) Declining to grant rights under trademark law for use of some
    trade names, trademarks, or service marks; or

f) Requiring indemnification of licensors and authors of that
    material by anyone who conveys the material (or modified versions of
    it) with contractual assumptions of liability to the recipient, for
    any liability that these contractual assumptions directly impose on
    those licensors and authors.

```

### Version A

```text

7. Additional Terms.

This part of section 7 says which terms you may attach to material you add to a covered work. There are two kinds. Additional permissions relax the License. Six other kinds of terms, listed at the end, supplement it. The passage does not say what happens to a term that fits neither kind.

"Convey", "covered work", "the Program" and "Appropriate Legal Notices" are defined elsewhere in the License and keep those meanings here.


Additional permissions

An additional permission is a term that supplements the License by making an exception to one or more of its conditions.

You may place additional permissions on material that you add to a covered work, as long as you have, or can give, appropriate copyright permission for that material.

The effect of an additional permission depends on how much of the Program it covers.

- If it applies to the entire Program, it is treated as though it were included in the License, to the extent that it is valid under applicable law.

- If it applies only to part of the Program, that part may be used separately under the permission. The entire Program remains governed by the License, without regard to the additional permission.

Additional permissions can be removed. When you convey a copy of a covered work, you may choose to remove any additional permissions from that copy, or from any part of it. An additional permission may also be written so that it requires its own removal in certain cases when you modify the work.


Other terms you may add

For material that you add to a covered work, you may supplement the License with terms of the kinds listed below, if the copyright holders of that material authorize you to do so. You may do this even where another provision of the License would say otherwise.

The terms may do any of the following.

a) Disclaim warranty or limit liability in a different way from sections 15 and 16 of the License.

b) Require that specified reasonable legal notices or author attributions be preserved, either in that material or in the Appropriate Legal Notices displayed by works that contain it.

c) Prohibit misrepresenting the origin of that material, or require that modified versions of it be marked in reasonable ways as different from the original version.

d) Limit the use of the names of the material's licensors or authors for publicity purposes.

e) Decline to grant rights under trademark law for the use of some trade names, trademarks or service marks.

f) Require indemnification of the material's licensors and authors. The duty to indemnify, that is, to compensate them, falls on anyone who conveys the material, or a modified version of it, and in doing so assumes liability to the recipient by contract. It covers any liability that those contractual assumptions directly impose on the licensors and authors.

```

### Version B

```text

7. Additional Terms

This part of the License covers the terms you may add to material that you add to a covered work. There are two groups, each with its own condition: additional permissions, and six other kinds of terms.

Two words here have the meaning this License gives them. To convey a work is to pass it on so that other people can make or receive copies. A covered work is the Program or a work based on the Program.


Additional permissions

"Additional permissions" are terms that supplement the terms of this License by making exceptions from one or more of its conditions.

You may place additional permissions on material that you add to a covered work, if you have or can give appropriate copyright permission for that material.

The effect of additional permissions depends on whether they apply to the entire Program or only to part of it.

- Additional permissions that apply to the entire Program are treated as though they were included in this License, to the extent that they are valid under applicable law.
- If additional permissions apply only to part of the Program, that part may be used separately under those permissions. But the entire Program remains governed by this License, without regard to the additional permissions.

When you convey a copy of a covered work, you may remove any additional permissions from that copy, or from any part of it, if you choose. Additional permissions may also be written to require their own removal in certain cases when you modify the work.


Six other kinds of terms

For material you add to a covered work, you may supplement the terms of this License with terms of the six kinds listed below, if the copyright holders of that material authorize you to. This applies despite any other provision of this License.

A term of this kind may:

a) disclaim warranty or limit liability differently from the terms of sections 15 and 16 of this License, or

b) require that specified reasonable legal notices or author attributions be preserved in that material or in the Appropriate Legal Notices displayed by works containing it, or

c) prohibit misrepresentation of the origin of that material, or require that modified versions of that material be marked in reasonable ways as different from the original version, or

d) limit the use for publicity purposes of names of licensors or authors of the material, or

e) decline to grant rights under trademark law for use of some trade names, trademarks, or service marks, or

f) require indemnification of the licensors and authors of that material, which means compensating them. The term may require it from anyone who conveys the material (or modified versions of it) with contractual assumptions of liability to the recipient, that is, anyone who conveys it and takes on liability to the recipient by contract. The indemnification covers any liability that these contractual assumptions directly impose on those licensors and authors.

This passage does not say what happens to terms that are neither additional permissions nor one of these six kinds.

```

## Case `en_technical`

**Reader.** a developer who uses git every day (commit, branch, merge, plain rebase) but has never used the --onto or --fork-point options.

### Source material (original text)

```text

--onto <newbase>::
	Starting point at which to create the new commits. If the
	`--onto` option is not specified, the starting point is
	`<upstream>`.  May be any valid commit, and not just an
	existing branch name.
+
As a special case, you may use "A\...B" as a shortcut for the
merge base of A and B if there is exactly one merge base. You can
leave out at most one of A and B, in which case it defaults to HEAD.

See TRANSPLANTING A TOPIC BRANCH WITH --ONTO above for examples.


--fork-point::
--no-fork-point::
	Use reflog to find a better common ancestor between `<upstream>`
	and `<branch>` when calculating which commits have been
	introduced by `<branch>`.
+
When `--fork-point` is active, 'fork_point' will be used instead of
`<upstream>` to calculate the set of commits to rebase, where
'fork_point' is the result of `git merge-base --fork-point <upstream>
<branch>` command (see linkgit:git-merge-base[1]).  If 'fork_point'
ends up being empty, the `<upstream>` will be used as a fallback.
+
If `<upstream>` or `--keep-base` is given on the command line, then
the default is `--no-fork-point`, otherwise the default is
`--fork-point`. See also `rebase.forkpoint` in linkgit:git-config[1].
+
If your branch was based on `<upstream>` but `<upstream>` was rewound and
your branch contains commits which were dropped, this option can be used
with `--keep-base` in order to drop those commits from your branch.
+
See also INCOMPATIBLE OPTIONS below.

```

### Version A

```text

git rebase: the --onto and --fork-point options

`--onto` sets where rebase creates the new commits. `--fork-point` changes how rebase calculates which commits to rebase.

In this text, `<upstream>` is the branch you name in a plain `git rebase <upstream>`, and `<branch>` is the branch being rebased.


--onto <newbase>

`<newbase>` is the starting point at which rebase creates the new commits. If you do not specify `--onto`, the starting point is `<upstream>`.

`<newbase>` may be any valid commit. It does not have to be the name of an existing branch.

As a special case, you may write `A...B` as a shortcut for the merge base of A and B, which is their best common ancestor. You may do this if there is exactly one merge base. You can leave out at most one of A and B, and the one you leave out defaults to HEAD.

For examples, see the section TRANSPLANTING A TOPIC BRANCH WITH --ONTO, earlier in the git-rebase manual page.


--fork-point and --no-fork-point

`--fork-point` makes rebase use the reflog to find a better common ancestor between `<upstream>` and `<branch>`. The reflog is git's local record of the commits a branch has pointed to. Rebase uses that ancestor when it calculates which commits `<branch>` has introduced.

The ancestor is called fork_point. When `--fork-point` is active, rebase uses fork_point instead of `<upstream>` to calculate the set of commits to rebase. fork_point is the result of this command (see git-merge-base(1)):

    git merge-base --fork-point <upstream> <branch>

If fork_point ends up empty, rebase falls back to `<upstream>`.

Which of the two is the default depends on the command line. If you give `<upstream>` or `--keep-base`, the default is `--no-fork-point`. Otherwise, the default is `--fork-point`. See also `rebase.forkpoint` in git-config(1).

Here is a case where `--fork-point` helps. Suppose your branch was based on `<upstream>`, then `<upstream>` was rewound, and your branch contains commits that the rewind dropped. You can use `--fork-point` together with `--keep-base` to drop those commits from your branch.

See also the section INCOMPATIBLE OPTIONS, later in the git-rebase manual page.

```

### Version B

```text

git rebase: the --onto and --fork-point options

A plain `git rebase <upstream>` decides two things for you. It decides which commits to replay, which are the ones your branch has and `<upstream>` does not. It also decides where to recreate them, which is on top of `<upstream>`. `--onto` changes where the commits go. `--fork-point` changes how git works out which commits to replay.

In what follows, `<branch>` is the branch being rebased.


--onto <newbase>

`<newbase>` is the starting point at which the new commits are created. If you do not give `--onto`, the starting point is `<upstream>`.

`<newbase>` may be any valid commit. It does not have to be the name of an existing branch.

For example, `git rebase --onto main topicA topicB` takes the commits that topicB has and topicA does not, and recreates them on top of main.

There is one special case. You may write `A...B` as a shortcut for the merge base of A and B, which is their common ancestor. This works only if A and B have exactly one merge base. You can leave out at most one of A and B, and the one you leave out defaults to HEAD. So `--onto main...` means the merge base of main and HEAD.

For examples, see the section TRANSPLANTING A TOPIC BRANCH WITH --ONTO earlier in this manual page.


--fork-point
--no-fork-point

To work out which commits `<branch>` has introduced, git needs a common ancestor of `<upstream>` and `<branch>`. With `--fork-point`, git uses the reflog to find a better common ancestor. The reflog is git's local record of where a branch has pointed in the past.

When `--fork-point` is active, git computes a commit called fork_point and uses it instead of `<upstream>` to calculate the set of commits to rebase. fork_point is the result of this command (see git-merge-base(1)).

    git merge-base --fork-point <upstream> <branch>

If fork_point turns out to be empty, git falls back to `<upstream>`.

The default depends on what you type.

- If you give `<upstream>` or `--keep-base` on the command line, the default is `--no-fork-point`.
- Otherwise the default is `--fork-point`.

See also `rebase.forkpoint` in git-config(1).

The option helps in this situation. Your branch was based on `<upstream>`. Then `<upstream>` was rewound, meaning it was moved back and lost commits it used to contain. Your branch still contains those dropped commits. Use `--fork-point` together with `--keep-base` to drop them from your branch.

See also INCOMPATIBLE OPTIONS later in this manual page.

```

## Case `en_admin`

**Reader.** the benefits manager of a small company that offers a group health plan, who needs to know what these rules change and whether they affect the company. Not a lawyer.

### Source material (original text)

```text

Transparency in Coverage

These final rules set forth requirements that amend the regulations under the Public Health Service Act, the Employee Retirement Income Security Act of 1974, and the Internal Revenue Code regarding price transparency reporting requirements for non- grandfathered group health plans and health insurance issuers offering non-grandfathered group and individual health insurance coverage. Specifically, these final rules are intended to improve the standardization, accuracy, and accessibility of public pricing disclosures in line with the goals of Executive Order 14221, "Making America Healthy Again by Empowering Patients With Clear, Accurate, and Actionable Healthcare Pricing Information." With respect to the In- network Rate and out-of-network Allowed Amount machine-readable files, these final rules aim to achieve these goals by adding new contextual files and additional data elements like product type, provider network name, and provider network identifier; changing the reporting level for aggregation of data; removing in-network rates for unlikely provider- to-service mappings; increasing the reporting period and lowering the claims threshold for out-of-network historical data; and reducing the reporting cadence. These final rules also aim to improve the findability of all publicly disclosed machine-readable files required under the Transparency in Coverage rules, including the prescription drug file, by requiring a text file containing contact information for the files, and a footer with website URLs. These final rules also require pricing information that is made available through an online consumer tool and on paper (upon request), to also be made available by phone, and establish that the satisfaction of such requirement also satisfies the requirements of section 114 of the No Surprises Act (including for grandfathered group health plans and health insurance issuers offering grandfathered group and individual health insurance coverage that are not otherwise subject to these final rules).

```

### Version A

```text

Transparency in Coverage: what the final rules change

Does this affect your company?

Yes, if your group health plan is not grandfathered. These final rules apply to non-grandfathered group health plans. They also apply to health insurance issuers, meaning insurers, that offer non-grandfathered group or individual health insurance coverage. A grandfathered plan is one that already existed when the Affordable Care Act was enacted in 2010 and has kept that status since.

If your plan is grandfathered, these rules do not otherwise apply to it. One point still mentions grandfathered plans. It concerns section 114 of the No Surprises Act and is described in part 3 below.


What the rules are

They are final rules that amend the regulations under three laws: the Public Health Service Act, the Employee Retirement Income Security Act of 1974 and the Internal Revenue Code. They change the price transparency reporting requirements for the plans and issuers named above.

Their purpose is to make public pricing disclosures more standardized, more accurate and more accessible. This follows the goals of Executive Order 14221, "Making America Healthy Again by Empowering Patients With Clear, Accurate, and Actionable Healthcare Pricing Information."


What changes

1. The In-network Rate file and the out-of-network Allowed Amount file

These are two of the machine-readable files, which are pricing data files published in a format that software can process. For these two files the rules aim to meet the goals above through five changes.

- They add new contextual files and additional data elements, such as product type, provider network name and provider network identifier.
- They change the level at which data is aggregated for reporting.
- They remove in-network rates for unlikely provider-to-service mappings, that is, rates listed for a provider and a service that the provider is unlikely to perform.
- For out-of-network historical data, they increase the reporting period and lower the claims threshold.
- They reduce the reporting cadence, so the files are reported less often.

2. Making the files easier to find

This change covers every publicly disclosed machine-readable file that the Transparency in Coverage rules require, including the prescription drug file. The rules require two things.

- A text file containing contact information for the files.
- A footer with website URLs.

3. Pricing information by phone

Pricing information that is made available through an online consumer tool, and on paper upon request, must also be made available by phone.

The rules also establish that meeting this phone requirement satisfies the requirements of section 114 of the No Surprises Act. This holds as well for grandfathered group health plans, and for health insurance issuers offering grandfathered group and individual health insurance coverage, which are not otherwise subject to these final rules.

```

### Version B

```text

Transparency in Coverage: what the final rules change

These final rules change the price transparency reporting requirements for non-grandfathered group health plans and for health insurers offering non-grandfathered coverage. They are intended to improve the standardization, accuracy, and accessibility of public pricing disclosures.


Does this affect your company?

It depends on whether your company's group health plan is grandfathered. Broadly, a grandfathered plan is one that already existed when the Affordable Care Act became law and has kept that status since.

- If the plan is non-grandfathered, the requirements in these final rules apply to it.
- If the plan is grandfathered, it comes up in one place only, at the end of the part on pricing information by phone.

The requirements also apply to insurers that offer non-grandfathered group and individual health insurance coverage. The final rules call them health insurance issuers.


What changes

The Transparency in Coverage rules require certain machine-readable files to be disclosed publicly. These are data files formatted for software to read. The final rules change two of those files, make all of them easier to find, and add pricing information by phone.

Changes to the In-network Rate and out-of-network Allowed Amount files

For these two machine-readable files, the final rules aim to improve standardization, accuracy, and accessibility by:

- adding new contextual files and additional data elements like product type, provider network name, and provider network identifier
- changing the reporting level for aggregation of data
- removing in-network rates for unlikely provider-to-service mappings, that is, unlikely pairings of a provider with a service
- increasing the reporting period and lowering the claims threshold for out-of-network historical data
- reducing the reporting cadence, so that reporting is less frequent

All the files become easier to find

The final rules also aim to improve the findability of all the publicly disclosed machine-readable files that the Transparency in Coverage rules require, including the prescription drug file. To do that, the final rules require:

- a text file containing contact information for the files, and
- a footer with website URLs

Pricing information by phone

Pricing information is made available through an online consumer tool and, upon request, on paper. The final rules require it to be made available by phone as well.

The final rules establish that meeting this phone requirement also satisfies the requirements of section 114 of the No Surprises Act. This holds as well for grandfathered group health plans, and for insurers offering grandfathered group and individual health insurance coverage, that are not otherwise subject to these final rules.


Where the final rules sit in the law

The final rules set forth requirements that amend the regulations under the Public Health Service Act, the Employee Retirement Income Security Act of 1974, and the Internal Revenue Code.

Their aim of improving public pricing disclosures is in line with the goals of Executive Order 14221, "Making America Healthy Again by Empowering Patients With Clear, Accurate, and Actionable Healthcare Pricing Information."

```

## Case `en_email`

**Reader.** people registered for a two-day academic workshop, many travelling from other cities.

### Source material (notes)

```text

Notes for an email to registered attendees of the Regional Audio Workshop
- venue changes. was Hartley Hall (main campus). now the Marlowe Building, 2nd floor, room 2.14, north campus. 25 min walk or bus 7 from the main gate, every 10 min
- reason: water damage in Hartley Hall after the storm on 3 March, building closed until April
- dates unchanged, 19-20 March. day 1 starts 9:30 not 9:00 because registration desk has to move
- poster session moves from day 1 afternoon to day 2 at 11:00, room 2.20, because 2.14 foyer is too small. posters max A1 portrait now, not A0 (boards are smaller)
- parking: north campus car park P4, free with code RAW26 at the barrier, only valid those two days
- accessibility: Marlowe has step-free entrance on the east side only, lift to 2nd floor. main entrance has stairs
- lunch still included both days. dinner on the 19th is still at the Old Mill, 19:30, but the shuttle now leaves from Marlowe east entrance at 19:00
- anyone who can't attend because of the change can get a full refund if they ask by 12 March. after that, 50 %
- remote presentation is possible for speakers only, must tell us by 10 March, we send a link
- questions: workshop@raw-example.org

```

### Version A

```text

Subject: Regional Audio Workshop: new venue, same dates (19 and 20 March)

The Regional Audio Workshop is moving from Hartley Hall to the Marlowe Building, on the north campus. We will be in room 2.14, on the 2nd floor. The dates stay the same, 19 and 20 March. On 19 March we start at 9:30, not 9:00, because we have to move the registration desk.

Hartley Hall has water damage after the storm on 3 March and is closed until April.

Two things have a deadline.
- Presenting remotely, by 10 March. Only speakers can present remotely. If you are a speaker and want to present remotely, you must tell us by 10 March. We will then send you a link.
- Refunds, by 12 March. If you cannot attend because of the change, you can get a full refund if you ask by 12 March. If you ask after 12 March, we refund 50%.

Getting to the Marlowe Building
The building is a 25-minute walk or a ride on bus 7 from the main gate. The bus runs every 10 minutes.

Parking
If you come by car, use car park P4 on the north campus. Parking is free if you enter the code RAW26 at the barrier. The code is valid only on 19 and 20 March.

Step-free access
The only step-free entrance to the Marlowe Building is on the east side. The main entrance has stairs. A lift goes to the 2nd floor.

Poster session
The poster session moves from the afternoon of 19 March to 20 March at 11:00, in room 2.20, because the foyer of room 2.14 is too small. The poster boards are smaller, so a poster can now be A1 portrait at most, not A0.

Lunch and dinner
Lunch is still included on both days. The dinner on 19 March is still at the Old Mill at 19:30. The shuttle to the dinner now leaves at 19:00 from the east entrance of the Marlowe Building.

Questions
Write to workshop@raw-example.org.

The organising committee

```

### Version B

```text

Subject: Regional Audio Workshop, 19-20 March: new venue, later start on day 1, new poster size

Dear attendee,

The Regional Audio Workshop has moved to a different building. It will take place in the Marlowe Building on the north campus, 2nd floor, room 2.14, and not in Hartley Hall. The dates are unchanged: 19 and 20 March.

Hartley Hall was damaged by water in the storm on 3 March and is closed until April. We are sorry for the disruption so close to the event. The move changes several other arrangements, listed below. Please check them, especially if you are presenting a poster, coming by car or need step-free access.

Getting to the Marlowe Building

- On foot, it is about 25 minutes from the main gate of the main campus.
- Bus 7 runs from the main gate every 10 minutes.
- By car, use car park P4 on the north campus. It is free for attendees: enter the code RAW26 at the barrier. The code works only on 19 and 20 March.
- The step-free entrance is on the east side of the building. The main entrance has stairs. A lift goes to the 2nd floor.

Changes to the programme

- Day 1 starts at 9:30 instead of 9:00, because the registration desk has to be moved.
- The poster session moves from the afternoon of day 1 to 11:00 on day 2, in room 2.20. The foyer outside room 2.14 is too small for it.
- Posters must now be A1 portrait at most, not A0, because the boards in the new room are smaller. If you have prepared an A0 poster, it will not fit.
- Lunch is still included on both days.
- The dinner on the 19th is still at the Old Mill at 19:30. The shuttle now leaves at 19:00 from the east entrance of the Marlowe Building.

If the change affects your plans

- If you can no longer attend because of the change, we will refund your registration in full if you ask by 12 March. After that date the refund is 50%.
- Speakers can present remotely. Tell us by 10 March and we will send you a link. Remote attendance is not available for other participants.

For refunds, remote presentations and any questions, write to workshop@raw-example.org.

We look forward to seeing you on the 19th.

The organising committee
Regional Audio Workshop

```

## Case `en_report`

**Reader.** owners of small online shops that use the payment service. Not engineers.

### Source material (notes)

```text

Notes for a summary to customers about last week's outage (customers are small online shops using our payment service, not engineers)
- Tuesday 4 Nov, 14:12 to 16:47 UTC, card payments failed for about 31% of attempts. bank transfers and wallets were not affected
- cause: we rotated a security certificate as scheduled. one of our three payment gateways still had the old one cached and rejected requests signed with the new one. our automatic failover did not trigger because the gateway reported itself as healthy
- we found it at 14:40 from customer reports, not from our monitoring. fixed by restarting the gateway at 16:47
- no card data exposed. no customer was charged twice. failed payments were not charged at all
- 1,840 shops had at least one failed payment. about 22,600 failed attempts total. we estimate two thirds of shoppers retried successfully
- shops will see the failed attempts in their dashboard marked "gateway error", from Thursday
- compensation: we waive transaction fees for all card payments on 4 Nov for affected shops, applied automatically on the November invoice. shops with more than 50 failed attempts can also ask for a credit, form in the dashboard, deadline 30 Nov
- what we change: monitoring now tests a real signed payment through each gateway every minute (done). certificate rotations will be done one gateway at a time with a 30 min wait between (from now on). failover will also trigger on error rate above 5% for 2 min, not only on health status (being rolled out, done by 21 Nov)
- we are sorry. status page was updated late (15:05), we will post within 10 min of confirming an incident from now on

```

### Version A

```text

Card payment failures on Tuesday 4 November: what happened and what we are doing about it

On Tuesday 4 November, between 14:12 and 16:47 UTC, about 31% of card payments made through our service failed. Bank transfers and wallet payments worked normally throughout.

No card data was exposed. No customer was charged twice, and a payment that failed was not charged at all.

The failure was our fault and we are sorry. This summary explains how it affected shops, what you will see in your dashboard, how we are compensating you, what went wrong and what we have changed.

How it affected shops

1,840 shops had at least one failed card payment, and there were about 22,600 failed attempts in total. We estimate that two thirds of the shoppers whose payment failed tried again and paid successfully.

What you will see in your dashboard

From Thursday, your dashboard will list every failed attempt from the outage, marked "gateway error". None of them resulted in a charge, so there is nothing for you to refund or correct.

Compensation

- If your shop had at least one failed payment, we are waiving the transaction fees on all your card payments from 4 November. This is applied automatically on your November invoice. You do not need to do anything.
- If your shop had more than 50 failed attempts, you can also ask for a credit. The request form is in your dashboard and the deadline is 30 November.

What went wrong

We run three systems, called gateways, that handle card payments. Every payment request is signed with a security certificate, a digital credential that proves the request is genuine. That afternoon we replaced the certificate with a new one, which is routine, scheduled maintenance.

One of the three gateways kept using a stored copy of the old certificate and rejected every request signed with the new one. Payments that went through that gateway failed. The other two gateways kept working.

When a gateway fails, payments are supposed to move automatically to the others. That did not happen, because the faulty gateway kept reporting that it was working properly.

We were also slow to notice and slow to tell you. Our monitoring did not detect the problem. We found out at 14:40, 28 minutes after it started, from customers who reported it. We did not update our status page until 15:05. We fixed the problem at 16:47 by restarting the gateway.

What we have changed

- Monitoring. We now send a real, signed payment through each gateway every minute, so that we detect a failure like this one ourselves. This is already in place.
- Certificate changes. From now on we replace certificates on one gateway at a time and wait 30 minutes before moving to the next, so a problem can affect only one gateway before we catch it.
- Automatic switching. A gateway will also be taken out of use when more than 5% of its payments fail for 2 minutes, whatever it reports about its own health. We are rolling this out now and it will be complete by 21 November.
- Status page. From now on we will post an update within 10 minutes of confirming an incident.

```

### Version B

```text

Card payment failures on Tuesday 4 November

On Tuesday 4 November, from 14:12 to 16:47 UTC, about 31% of card payment attempts through our service failed. Bank transfers and wallets were not affected. We are sorry.

No card data was exposed. No customer was charged twice, and failed payments were not charged at all.

Affected shops pay no transaction fees on their card payments of 4 November, and some can also ask for a credit. The details are below.

How to check whether your shop was affected

From Thursday, your dashboard will show the failed attempts, marked "gateway error".

Across all shops, 1,840 had at least one failed payment, and there were about 22,600 failed attempts in total. We estimate that two thirds of the shoppers whose payment failed tried again and paid successfully.

What affected shops receive

- No transaction fees for 4 November. If your shop was affected, we waive the transaction fees on all your card payments of 4 November. You do not need to do anything. We apply this automatically on your November invoice.
- A credit, if you ask for one. If your shop had more than 50 failed attempts, you can also ask for a credit. The form is in your dashboard, and the deadline is 30 November.

What went wrong

On 4 November we replaced a security certificate, as scheduled. Our systems use the certificate to sign each payment request, so that the system receiving the request can check that it is genuine.

Card payments pass through one of our three payment gateways. One gateway still held a saved copy of the old certificate, so it rejected requests signed with the new one.

When a gateway fails, our automatic failover is meant to move payments to the other gateways. The failover did not start, because the faulty gateway reported itself as healthy.

Our monitoring did not detect the failure. We found it at 14:40 from customer reports, and we fixed it at 16:47 by restarting the gateway.

We also updated our status page late, at 15:05.

What we are changing

- Monitoring. Every minute, our monitoring now sends a real signed payment through each gateway to test it. This is already in place.
- Certificate replacements. From now on we replace a certificate on one gateway at a time and wait 30 minutes between gateways.
- Failover. The failover will also start when the error rate stays above 5% for 2 minutes, and not only when a gateway reports that it is unhealthy. We are rolling this out and it will be done by 21 November.
- Status page. From now on we will post on the status page within 10 minutes of confirming an incident.

```

## Case `en_instructions`

**Reader.** new staff at a research organisation who are about to make their first work trip.

### Source material (notes)

```text

Notes for a how-to page for new staff: getting travel expenses reimbursed
- you need approval BEFORE booking. form T1 in the staff portal, your line manager approves, usually 2 working days. trips over 1,500 EUR also need the head of department, add 3 more days
- book flights and trains through the travel desk (traveldesk@example.org), they pay directly so you don't claim those. if you book yourself without approval from the travel desk it is not reimbursed, except if the travel desk told you in writing to do so
- hotels: you book and pay yourself. limit 140 EUR per night, 180 in capital cities. above the limit you pay the difference unless approved on the T1
- meals: no receipts needed. flat daily allowance 45 EUR, reduced by 20% for each meal provided (conference lunch etc). travel days count as half days
- local transport: receipts needed for anything over 10 EUR. taxis only if no public transport or you carry equipment, say why on the claim
- claim with form T2 within 30 days after you return. after 30 days needs finance director sign-off, after 90 days it is not paid
- attach receipts as PDF or photo. original paper receipts keep for 12 months, auditors may ask
- foreign currency: we use the rate on your card statement if you attach it, otherwise the ECB rate on the day of the expense
- money arrives with the next salary payment if the T2 is approved by the 10th of the month, otherwise the month after
- personal days added to a trip: allowed, but hotel and allowance for those days are not covered and the flight comparison quote must show it did not cost more
- help: finance-help@example.org

```

### Version A

```text

How to get your travel expenses reimbursed

Get approval before you book anything. The travel desk then books and pays for your flights and trains. You pay for your hotel and local transport yourself, you receive a flat daily allowance for meals, and you claim within 30 days after you return.

Follow the steps in order, because some expenses are not reimbursed if you skip one. If you plan to add personal days to the trip, read "If you add personal days to the trip" below before you book.

1. Get approval before you book anything

Fill in form T1 in the staff portal. Your line manager approves it, usually within 2 working days.

A trip that costs more than 1,500 EUR also needs the approval of the head of department. Allow 3 more days for this.

If you expect your hotel to cost more than the limit in step 3, ask for approval of the higher price on the T1.

2. Book flights and trains through the travel desk

Book your flights and trains through the travel desk (traveldesk@example.org). The travel desk pays for them directly, so you do not claim them.

Do not book a flight or a train yourself. A ticket you book without the travel desk's approval is not reimbursed, unless the travel desk told you in writing to book it yourself.

3. Book and pay for your hotel yourself

The limit is 140 EUR per night, or 180 EUR per night in a capital city. If your hotel costs more than the limit, you pay the difference, unless the higher price was approved on your T1.

4. On the trip: meals, local transport and receipts

Meals. You receive a flat daily allowance of 45 EUR, and you need no receipts for meals. The daily allowance is reduced by 20% for each meal that is provided to you, for example a conference lunch. On a full day with one meal provided, you receive 36 EUR. A travel day counts as half a day.

Local transport. You need a receipt for anything over 10 EUR. Take a taxi only if there is no public transport or if you are carrying equipment, and give the reason on the claim.

5. Claim within 30 days after you return

Fill in form T2 and attach your receipts as PDF files or photos. Keep the original paper receipts for 12 months, because auditors may ask for them.

If you claim after 30 days, the finance director must sign off the claim. After 90 days, the claim is not paid.

For an expense in a foreign currency, we use the exchange rate on your card statement if you attach the statement. If you do not attach it, we use the European Central Bank (ECB) rate on the day of the expense.

When the money arrives

If your T2 is approved by the 10th of the month, the money arrives with the next salary payment. If it is approved after the 10th, the money arrives the month after.

If you add personal days to the trip

You can add personal days to a work trip. Two rules apply.

- The hotel and the daily allowance for the personal days are not covered.
- The flight comparison quote must show that the flight did not cost more because of the personal days.

Help

Write to finance-help@example.org.

```

### Version B

```text

How to get your travel expenses reimbursed

This page takes you through a work trip in order: what to do before you travel, what is covered while you are away, and how to claim when you are back.

Two rules cause the most trouble if missed. Get approval before you book anything, and submit your claim within 30 days of returning.

BEFORE THE TRIP

1. Get approval.
Fill in form T1 in the staff portal before you book anything. Your line manager approves it, usually within 2 working days. If the trip costs more than 1,500 EUR, the head of department must approve it too, which adds 3 more days.

2. Ask the travel desk to book your flights and trains.
Write to traveldesk@example.org. The travel desk pays for the tickets directly, so you have nothing to claim for them.
Do not book flights or trains yourself. A ticket you book yourself is not reimbursed, unless the travel desk told you in writing to book it.

3. Book and pay for your hotel yourself.
The limit is 140 EUR per night, or 180 EUR per night in capital cities. If your hotel costs more, you pay the difference, unless the higher rate was approved on your T1. If you expect to go over the limit, ask for it on the T1 before you book.

DURING THE TRIP

Hotel
You pay and claim the cost afterwards, up to the limit above. Keep the receipt.

Meals
You do not claim what you spend and you do not need receipts. You receive a flat allowance of 45 EUR per day instead.
- The allowance is reduced by 20% (9 EUR) for each meal that is provided for you, such as a conference lunch.
- Travel days count as half days (22.50 EUR).

Local transport
Keep a receipt for anything that costs more than 10 EUR.
Taxis are reimbursed only if there was no public transport or you were carrying equipment. Give the reason on your claim.

Expenses in a foreign currency
If you attach your card statement, we use the exchange rate shown on it. If you do not, we use the European Central Bank (ECB) rate for the day of the expense.

AFTER THE TRIP

1. Submit form T2 within 30 days of your return.
- Within 30 days: the claim is processed normally.
- After 30 days: the claim needs sign-off from the finance director.
- After 90 days: the claim is not paid.

2. Attach your receipts as PDFs or photos.
Keep the original paper receipts for 12 months. Auditors may ask to see them.

3. Wait for the payment.
If your T2 is approved by the 10th of the month, the money arrives with your next salary payment. If it is approved later, it arrives with the salary payment of the following month.

ADDING PERSONAL DAYS TO A TRIP

You may add personal days to a work trip, on two conditions.
- The hotel and the meal allowance for those days are not covered.
- You need a flight comparison quote showing that the flights did not cost more because of the extra days.

HELP

Write to finance-help@example.org.

```
