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

### Versión B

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

### Versión B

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

### Versión B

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
