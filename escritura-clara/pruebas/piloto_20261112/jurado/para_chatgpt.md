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

**Lector.** una persona que recibió un viernes una notificación de su ayuntamiento que le da diez días para presentar un documento, y quiere saber cómo se cuentan esos días y qué pasa si el último cae en un festivo. No es abogada.

### Material de partida (texto original)

```text

Artículo 30. Cómputo de plazos.
1. Salvo que por Ley o en el Derecho de la Unión Europea se disponga otro cómputo, cuando los plazos se señalen por horas, se entiende que éstas son hábiles. Son hábiles todas las horas del día que formen parte de un día hábil.

Los plazos expresados por horas se contarán de hora en hora y de minuto en minuto desde la hora y minuto en que tenga lugar la notificación o publicación del acto de que se trate y no podrán tener una duración superior a veinticuatro horas, en cuyo caso se expresarán en días.

2. Siempre que por Ley o en el Derecho de la Unión Europea no se exprese otro cómputo, cuando los plazos se señalen por días, se entiende que éstos son hábiles, excluyéndose del cómputo los sábados, los domingos y los declarados festivos.

Cuando los plazos se hayan señalado por días naturales por declararlo así una ley o por el Derecho de la Unión Europea, se hará constar esta circunstancia en las correspondientes notificaciones.

3. Los plazos expresados en días se contarán a partir del día siguiente a aquel en que tenga lugar la notificación o publicación del acto de que se trate, o desde el siguiente a aquel en que se produzca la estimación o la desestimación por silencio administrativo.

4. Si el plazo se fija en meses o años, éstos se computarán a partir del día siguiente a aquel en que tenga lugar la notificación o publicación del acto de que se trate, o desde el siguiente a aquel en que se produzca la estimación o desestimación por silencio administrativo.

El plazo concluirá el mismo día en que se produjo la notificación, publicación o silencio administrativo en el mes o el año de vencimiento. Si en el mes de vencimiento no hubiera día equivalente a aquel en que comienza el cómputo, se entenderá que el plazo expira el último día del mes.

5. Cuando el último día del plazo sea inhábil, se entenderá prorrogado al primer día hábil siguiente.

6. Cuando un día fuese hábil en el municipio o Comunidad Autónoma en que residiese el interesado, e inhábil en la sede del órgano administrativo, o a la inversa, se considerará inhábil en todo caso.

7. La Administración General del Estado y las Administraciones de las Comunidades Autónomas, con sujeción al calendario laboral oficial, fijarán, en su respectivo ámbito, el calendario de días inhábiles a efectos de cómputos de plazos. El calendario aprobado por las Comunidades Autónomas comprenderá los días inhábiles de las Entidades Locales correspondientes a su ámbito territorial, a las que será de aplicación.

Dicho calendario deberá publicarse antes del comienzo de cada año en el diario oficial que corresponda, así como en otros medios de difusión que garanticen su conocimiento generalizado.

8. La declaración de un día como hábil o inhábil a efectos de cómputo de plazos no determina por sí sola el funcionamiento de los centros de trabajo de las Administraciones Públicas, la organización del tiempo de trabajo o el régimen de jornada y horarios de las mismas.

```

### Versión A

```text

Cómo contar los diez días de la notificación del ayuntamiento

Si no hay festivos por medio, tu último día para presentar el documento es el viernes que cae catorce días después de recibir la notificación, ese viernes incluido. Cada festivo entre semana retrasa ese final un día hábil. Las reglas están en el artículo 30 de la Ley 39/2015 y son estas.

1. Solo cuentan los días hábiles

Cuando una notificación da un plazo en días y no dice otra cosa, se trata de días hábiles. Son hábiles todos los días menos los sábados, los domingos y los festivos.

2. El plazo empieza al día siguiente de la notificación

El día en que recibiste la notificación no cuenta. Como fue un viernes, y el sábado y el domingo tampoco cuentan, tu día 1 es el lunes.

3. La cuenta sin festivos

Días 1 a 5. De lunes a viernes de la primera semana.
Días 6 a 10. De lunes a viernes de la segunda semana.

El día 10, viernes, es el último en que puedes presentar el documento.

4. Qué pasa con los festivos

Un festivo no se cuenta, se salta. Por eso, en un plazo de días hábiles el último día nunca cae en festivo. Lo que hace el festivo es alargar el plazo.

Por cada festivo que caiga de lunes a viernes dentro de la cuenta, el final se retrasa un día hábil. Con un festivo, tu último día pasa del viernes al lunes siguiente. Con dos, pasa al martes. Da igual que el festivo esté a mitad del plazo o sea el propio viernes final.

5. Qué festivos cuentan

Cuentan los días que figuran como inhábiles en los calendarios oficiales. El Estado y cada comunidad autónoma publican el suyo antes de que empiece el año, en su boletín oficial y en otros medios. El de la comunidad autónoma incluye los festivos locales de sus municipios.

Si vives en un municipio o en una comunidad autónoma distintos de los del ayuntamiento que te notifica, se tienen en cuenta los festivos de los dos sitios. Un día que sea festivo en uno solo de ellos tampoco cuenta.

6. Si la notificación dice «días naturales»

Mira si tu notificación lo dice. Un plazo se cuenta en días naturales solo cuando una ley o una norma europea lo establece, y entonces la notificación tiene que indicarlo. Si no lo indica, son días hábiles.

En días naturales cuentan todos los días, también los sábados, los domingos y los festivos. El plazo empieza igualmente al día siguiente de la notificación. Diez días naturales contados desde un viernes terminan el segundo lunes después de ese viernes. Si ese último día es sábado, domingo o festivo, el plazo se prorroga hasta el primer día hábil siguiente.

7. Hábil no significa abierto

Que un día sea hábil sirve para contar el plazo. No fija por sí solo qué días abre la oficina del ayuntamiento ni con qué horario. Compruébalo antes de dejar la entrega para el último día.

El artículo 30 regula también los plazos fijados en horas, en meses y en años. No afectan a un plazo de diez días y por eso no se explican aquí.

```

### Versión B

```text

Cómo se cuentan los diez días de tu notificación

Tus diez días son días hábiles, salvo que la notificación diga que son días naturales, que son todos los del calendario. Los sábados, los domingos y los festivos no son hábiles y no se cuentan. La cuenta empieza el día siguiente al de la notificación. Como la recibiste un viernes, tu día 1 es el lunes. Si no hay ningún festivo en medio, el día 10 es el viernes que cae dos semanas después de recibirla. Si ese viernes es festivo, el plazo termina el primer día hábil que venga después.


Primero, mira cómo expresa el plazo tu notificación

- Si dice «diez días» o «diez días hábiles», cuentas solo los días hábiles. Es la regla general.
- Si dice «diez días naturales», cuentas todos los días, también los sábados, los domingos y los festivos.

Los días son hábiles siempre que una ley o el Derecho de la Unión Europea no establezcan otra forma de contar. Cuando una ley o el Derecho de la Unión Europea fijan el plazo en días naturales, la notificación tiene que decirlo. Si la tuya no lo dice, cuenta días hábiles.


Cómo contar diez días hábiles

1. No cuentes el día en que recibiste la notificación. La cuenta empieza el día siguiente.
2. Sáltate los sábados, los domingos y los festivos. El día siguiente a tu viernes es un sábado, y por eso tu día 1 es el lunes, si ese lunes no es festivo.
3. Cuenta hasta diez. El día 10 es el último del plazo.

Sin festivos, la cuenta queda así.

- Viernes. Recibes la notificación. No se cuenta.
- Sábado y domingo. No se cuentan.
- De lunes a viernes de la primera semana. Son los días 1, 2, 3, 4 y 5.
- Sábado y domingo. No se cuentan.
- De lunes a viernes de la segunda semana. Son los días 6, 7, 8, 9 y 10.

El último día del plazo es el viernes de la segunda semana.


Qué pasa si hay un festivo

Un festivo no se cuenta, caiga donde caiga. Cada festivo que cae entre lunes y viernes dentro de tu cuenta retrasa el final un día hábil.

- Si el festivo cae en medio, por ejemplo el miércoles de la primera semana, el día 10 pasa del viernes de la segunda semana al lunes siguiente.
- Si el festivo es el viernes de la segunda semana, el resultado es el mismo. El último día es el lunes siguiente.
- Si ese lunes también es festivo, el último día es el martes.

La ley lo dice además como regla general. Cuando el último día de un plazo es inhábil, el plazo se entiende prorrogado al primer día hábil siguiente. Inhábil es el día que no es hábil, o sea un sábado, un domingo o un festivo.


Qué festivos cuentan y dónde consultarlos

Cuentan los días que figuran en los calendarios oficiales de días inhábiles. La Administración General del Estado y cada comunidad autónoma fijan el suyo, ajustado al calendario laboral oficial. El calendario de tu comunidad autónoma incluye los días inhábiles de los ayuntamientos y demás entidades locales de su territorio, y es el que se aplica a esas entidades. Ahí tienen que estar, por tanto, las fiestas locales de tu municipio. Cada calendario tiene que publicarse antes de que empiece cada año en el diario oficial que corresponda, que es el Boletín Oficial del Estado o el boletín de tu comunidad autónoma, y en otros medios que garanticen que todo el mundo pueda conocerlo.

Si no vives en el mismo municipio o en la misma comunidad autónoma en que tiene su sede el órgano que te notifica, que aquí es tu ayuntamiento, mira los festivos de los dos lugares. Un día que es hábil en uno e inhábil en el otro se considera inhábil siempre, y no se cuenta.


Si tu notificación dice «días naturales»

Cuentas todos los días desde el sábado, que es el día siguiente al de la notificación. El día 10 es el lunes de la segunda semana, diez días después del viernes en que la recibiste. Si ese lunes es festivo, el plazo termina el primer día hábil siguiente, porque la regla del último día inhábil no distingue entre clases de plazo.


Que un día sea inhábil no significa que la oficina cierre

Declarar un día hábil o inhábil sirve para contar plazos. Por sí solo no decide si las oficinas de la Administración funcionan ese día, ni cómo organizan su tiempo de trabajo, su jornada o sus horarios. Un sábado no se cuenta en tu plazo aunque la oficina abra. Y que un día sea hábil no te asegura un horario de atención, así que conviene consultar el de tu ayuntamiento antes de ir.


Otras reglas del mismo artículo

No afectan a un plazo de diez días. Te sirven si otra notificación te da un plazo en horas, en meses o en años.

Plazos en horas. Salvo que una ley o el Derecho de la Unión Europea dispongan otra forma de contar, las horas son hábiles. Son hábiles todas las horas de un día hábil. El plazo se cuenta de hora en hora y de minuto en minuto, desde la hora y el minuto en que se produce la notificación o la publicación del acto. Un plazo en horas no puede durar más de veinticuatro horas. Si dura más, se expresa en días.

Plazos en meses o en años. Empiezan a contar el día siguiente al de la notificación, igual que los plazos en días. Terminan el mismo día en que se produjo la notificación, pero del mes o del año en que vence el plazo. Un plazo de un mes notificado el 15 de marzo termina el 15 de abril. Si en el mes de vencimiento no hay un día equivalente a aquel en que comienza la cuenta, el plazo termina el último día de ese mes. Un plazo de un mes notificado el 31 de enero termina el último día de febrero.

Plazos que empiezan sin una notificación. Hay actos que no se notifican a cada persona, sino que se publican. Y hay casos de silencio administrativo, en los que la Administración no resuelve a tiempo y esa falta de respuesta vale como un sí (estimación) o como un no (desestimación). En esos casos, el plazo en días, en meses o en años empieza el día siguiente al de la publicación, o el día siguiente a aquel en que se produce la estimación o la desestimación por silencio. Para saber cuándo termina un plazo en meses o en años, el día de referencia es el de la publicación o el del silencio.


Lo que el artículo no dice

El artículo solo regula cómo se cuenta el plazo. No dice qué pasa si presentas el documento después del último día, ni si puedes pedir más tiempo, ni dónde o cómo presentarlo. Mira si tu notificación lo indica y, si no, pregúntalo en tu ayuntamiento.

Esta explicación sigue el artículo 30 de la Ley 39/2015, del Procedimiento Administrativo Común de las Administraciones Públicas, en el texto consolidado del Boletín Oficial del Estado. Ayuda a leer el artículo y no lo sustituye. Si hay una diferencia entre los dos, vale lo que dice la ley.

```

## Caso `es_decreto`

**Lector.** la dueña de una empresa uruguaya de software con doce empleados, que quiere que su equipo trabaje dos días por semana desde la casa y necesita saber qué tiene que acordar por escrito con cada empleado y qué reglas de horario rigen. No es abogada.

### Material de partida (texto original)

```text

Decreto N° 86/022. Reglamentación de la Ley N° 19.978 relativa al teletrabajo.

Artículo 1. (Teletrabajo). Entiéndese por "teletrabajo" la prestación de trabajo total o parcial (régimen híbrido), fuera del ámbito físico proporcionado por el empleador, utilizando preponderantemente las tecnologías de la información y de la comunicación, ya sea en forma interactiva o no (online - offline).
En los casos que la prestación de trabajo sea parcialmente realizada (régimen híbrido) en las condiciones antedichas, habrá teletrabajo cuando las partes así lo establezcan de común acuerdo.

Artículo 3. (Contrato laboral). El teletrabajador y el empleador deberán pactar por escrito, al inicio o durante la vigencia de la relación laboral, la modalidad de teletrabajo.
En el documento deberá constar:
- Que la modalidad del teletrabajo se pacta en forma voluntaria.
- El lugar o los lugares desde los que se prestará el teletrabajo, o en su caso la posibilidad de que el teletrabajador los elija libremente, pudiendo incluso, ser más de uno alternativamente.
- Si existe combinación de prestación de trabajo presencial y teletrabajo, y en su caso, la forma en que esto se organiza.
- Si existen horarios o rangos horarios en los que el teletrabajador distribuirá sus horas de trabajo.
- Los tiempos de descanso (intermedio, entre jornadas y semanal) y de desconexión.
- Sistema de registro de asistencia y horario con una breve descripción del mismo, en aquellos casos en que el empleador resuelva implementar tales registros.
- La forma de provisión de las tecnologías de la información necesarias para el desarrollo del teletrabajo.
El teletrabajador deberá comunicar cualquier cambio de domicilio, o de las condiciones de salud y seguridad del lugar de trabajo, ya sean transitorias o permanentes.

Artículo 4. (Del cambio de la modalidad de trabajo). La modificación permanente de la modalidad de trabajo presencial a la de teletrabajo y de teletrabajo a presencial, deberá contar con el común acuerdo de partes y documentarse por escrito. Salvo que las partes acuerden expresamente otra cosa, se entenderán permanentes aquellas modificaciones que determinen que la prestación de trabajo se realiza en una u otra modalidad durante más de 45 (cuarenta y cinco) días.
En caso de que el teletrabajo se haya acordado luego de iniciado un vínculo presencial, tanto el empleador como el teletrabajador tendrán derecho a retornar a la modalidad presencial dentro de los 90 (noventa) días corridos de iniciado el teletrabajo, con una comunicación previa a la otra parte no inferior a 7 (siete) días corridos. Dicha comunicación deberá efectuarse por escrito o por cualquier medio electrónico.

Artículo 5. (Jornada laboral). El total del tiempo efectivamente trabajado no superará el máximo legal de horas semanales de trabajo aplicable a la actividad a la que pertenece la empresa o institución empleadora, o el límite establecido contractualmente. Deberán observarse asimismo los descansos intermedios, entre jornadas y semanales, así como el derecho a la desconexión.
El teletrabajador podrá distribuir libremente su jornada en los horarios que mejor se adapten a sus necesidades, considerando el horario de funcionamiento y las necesidades de la empresa, en función del tipo de servicio o actividad que desarrolla el empleador; todo ello sin perjuicio de lo que respecto al horario de trabajo se establezca en el contrato de trabajo.
El exceso de trabajo diario respecto de la jornada legal o convencional no constituirá trabajo extraordinario y por lo tanto no dará lugar al pago de horas extras. Se abonará como hora extra, con las tasas de recargo que correspondan, las horas de trabajo que superen el límite de jornada semanal legal o contractual aplicable al teletrabajador.
Las disposiciones del artículo 8 de la Ley que se reglamenta serán aplicables a la totalidad de las jornadas trabajadas en régimen de teletrabajo parcial o híbrido.

Artículo 9. (Derecho a la desconexión). Deberá existir una desconexión mínima de 8 (ocho) horas continuas entre una jornada y la siguiente. Las partes acordarán el horario de desconexión y se establecerá en el contrato de trabajo. Todo teletrabajador tiene derecho a la desconexión en los tiempos de descanso y licencias, y durante ese periodo el teletrabajador tiene derecho a no responder comunicaciones, órdenes u otros requerimientos.
El teletrabajador no podrá ser sancionado por el ejercicio de su derecho a oponerse a cumplir tareas en el período de desconexión.

```

### Versión A

```text

Teletrabajo dos días por semana. Qué acordar por escrito y qué reglas de horario rigen

Podés hacerlo, pero no imponerlo. Trabajar dos días por semana desde la casa es lo que el decreto llama régimen híbrido, y en ese régimen hay teletrabajo cuando vos y el empleado lo establecen de común acuerdo. El acuerdo va por escrito, uno con cada empleado, y tiene que decir siete cosas. Sobre el horario, el límite de horas es semanal y no diario, el empleado distribuye sus horas respetando lo que diga el contrato, y entre una jornada y la siguiente tiene que haber al menos 8 horas continuas de desconexión.


Qué es teletrabajo para el decreto

Es el trabajo que se presta, en todo o en parte, fuera del lugar físico que proporciona el empleador y usando sobre todo las tecnologías de la información y de la comunicación. Vale tanto si el empleado trabaja conectado en forma interactiva como si no. El trabajo de tu equipo desde la casa encaja en esa definición. Como ocupa solo una parte de la semana, es un régimen híbrido y necesita ese común acuerdo.

En el decreto, vos sos el empleador y el empleado que teletrabaja es el teletrabajador.


Qué tiene que decir el acuerdo escrito

Vos y cada empleado tienen que pactar el teletrabajo por escrito. Con doce empleados son doce acuerdos. Se puede pactar al empezar la relación laboral o mientras dura, así que sirve para quienes ya trabajan con vos y para quien contrates después.

El documento tiene que decir estas siete cosas.

1. Que el teletrabajo se pacta en forma voluntaria.
2. Desde qué lugar o lugares va a teletrabajar el empleado. En vez de fijarlos, el documento puede decir que el empleado los elige libremente, y pueden ser más de uno, que usa en forma alternada.
3. Si se combina trabajo presencial con teletrabajo y, si es así, cómo se organiza. Es tu caso. Acá va, por ejemplo, cuántos días por semana son desde la casa y cuáles son, o cómo se eligen.
4. Si hay horarios o rangos horarios en los que el empleado va a distribuir sus horas de trabajo. Si necesitás que el equipo coincida a ciertas horas, este es el lugar para escribirlo.
5. Los tiempos de descanso y de desconexión. Los descansos son el intermedio, que va dentro de la jornada, el que va entre una jornada y la siguiente y el semanal.
6. El sistema de registro de asistencia y de horario, con una descripción breve. Va solo si resolvés llevar ese registro.
7. Cómo se proveen las tecnologías de la información necesarias para teletrabajar.

Aparte de lo que se pacta, el decreto le pone al empleado una obligación. Tiene que comunicar cualquier cambio de domicilio o de las condiciones de salud y seguridad del lugar de trabajo, sean transitorias o permanentes.


Qué reglas de horario rigen

El límite de horas es semanal. El total del tiempo efectivamente trabajado no puede superar el máximo legal de horas semanales que se aplica a la actividad de tu empresa, o el límite que fije el contrato. El decreto no dice cuántas horas son. En Uruguay el máximo legal habitual es de 44 horas semanales en el comercio y los servicios y de 48 en la industria. Ese dato no sale del decreto, así que confirmá cuál rige en tu empresa.

El empleado distribuye sus horas. Puede repartir su jornada libremente, en los horarios que mejor se adapten a sus necesidades. Al hacerlo tiene que considerar el horario de funcionamiento y las necesidades de la empresa, según el tipo de servicio o de actividad que desarrolla. Esa libertad no deja sin efecto lo que el contrato diga sobre el horario. Por eso, si querés horas fijas en las que todos estén disponibles, escribilas en el acuerdo, en el punto 4 de la lista.

Las horas extra se cuentan por semana. Si un día el empleado trabaja más que la jornada diaria que fija la ley o la que se pactó, ese exceso no es trabajo extraordinario y no se paga como hora extra. Se pagan como hora extra, con el recargo que corresponda, las horas que superen el límite semanal, legal o contractual, que se aplica a ese empleado. Por ejemplo, con un límite de 44 horas semanales, un empleado que un día trabaja 10 horas no genera horas extra por ese día. Si al cerrar la semana trabajó 44 horas o menos, no hay horas extra. Si trabajó 47, hay 3.

Los descansos y la desconexión tienen que respetarse.

- Rigen los descansos intermedios, entre jornadas y semanales. Los artículos que se explican acá no dicen cuánto dura cada uno.
- Entre una jornada y la siguiente tiene que haber una desconexión de al menos 8 horas continuas.
- Vos y el empleado acuerdan el horario de desconexión, y ese horario se escribe en el contrato de trabajo. Puede ser, por ejemplo, de las 20 a las 8.
- El empleado tiene derecho a la desconexión en los tiempos de descanso y en las licencias. Durante ese tiempo tiene derecho a no responder comunicaciones, órdenes ni otros requerimientos.
- No podés sancionarlo por negarse a cumplir tareas en el período de desconexión.

Para los días en la oficina, el decreto remite a la ley. Dice que el artículo 8 de la Ley 19.978, que es la ley de teletrabajo, se aplica a la totalidad de las jornadas trabajadas en régimen de teletrabajo parcial o híbrido. Ese artículo es de la ley y no del decreto, y no está explicado acá. Leída al pie de la letra, la frase alcanza a todas las jornadas de un empleado en régimen híbrido, también las que hace en la oficina. Como de eso depende cómo se cuentan las horas de los días presenciales, leé ese artículo o consultalo antes de fijar los horarios.


Cómo se cambia de modalidad y cómo se vuelve a lo presencial

Un cambio permanente necesita acuerdo y un escrito. Pasar de trabajo presencial a teletrabajo, o de teletrabajo a presencial, en forma permanente requiere el común acuerdo de las dos partes y tiene que documentarse por escrito. Un cambio se entiende permanente cuando hace que el trabajo se realice en una u otra modalidad durante más de 45 días, salvo que vos y el empleado acuerden expresamente otra cosa. Tu plan está pensado para durar, así que entra en esta regla.

En los primeros 90 días cualquiera de los dos puede volver atrás. Si el teletrabajo se acordó después de iniciado un vínculo presencial, como pasa con tu equipo actual, tanto vos como el empleado tienen derecho a volver a la modalidad presencial dentro de los 90 días corridos desde que empezó el teletrabajo. Quien quiera volver le avisa a la otra parte con no menos de 7 días corridos de anticipación, por escrito o por cualquier medio electrónico. Los días corridos son todos los del calendario, también los sábados, los domingos y los feriados.

El decreto no aclara si lo que tiene que caer dentro de los 90 días es el aviso o la vuelta misma. Con un aviso dado a más tardar el día 83, la vuelta cabe dentro de los 90 días en las dos lecturas.

El decreto da este derecho cuando el teletrabajo se acordó después de iniciado un vínculo presencial. No lo menciona para quien entra a la empresa ya con teletrabajo. Pasados los 90 días, volver a lo presencial en forma permanente es otro cambio de modalidad, y necesita de nuevo el acuerdo de las dos partes y un escrito.


Lo que estos artículos no dicen

- Quién paga los equipos y la conexión. Solo exigen que el acuerdo diga cómo se proveen las tecnologías.
- Qué pasa si no hay acuerdo escrito.
- Desde cuándo rigen estas reglas.

Esta explicación cubre los artículos 1, 3, 4, 5 y 9 del Decreto 86/022, que reglamenta la Ley 19.978 de teletrabajo. El decreto tiene otros artículos que no están acá. Ayuda a leer el decreto y no lo reemplaza. Si hay una diferencia entre los dos, vale lo que dice el decreto.

```

### Versión B

```text

Teletrabajo dos días por semana. Qué acordar por escrito con cada empleado y qué reglas de horario rigen

Para que su equipo trabaje dos días por semana desde la casa, usted necesita un acuerdo escrito y voluntario con cada uno de los doce empleados. No alcanza con comunicarlo ni puede imponerlo. Lo que sigue resume los artículos 1, 3, 4, 5 y 9 del Decreto 86/022, que reglamenta la ley de teletrabajo (Ley 19.978).

Su caso es un régimen híbrido

El decreto llama teletrabajo a trabajar fuera del local que proporciona el empleador, todo el tiempo o una parte, usando sobre todo tecnologías de la información y la comunicación. Cuando es solo una parte del tiempo, como dos días por semana, se trata de un régimen híbrido. En el régimen híbrido hay teletrabajo únicamente si usted y el empleado lo establecen de común acuerdo.

Qué debe decir el acuerdo con cada empleado

El acuerdo se hace por escrito. Puede firmarse al empezar la relación laboral o en cualquier momento posterior. En el documento tiene que constar lo siguiente.

1. Que el teletrabajo se pacta en forma voluntaria.
2. El lugar o los lugares desde los que trabajará el empleado, o que puede elegirlos libremente. Pueden ser varios, en forma alternada.
3. Que se combinan trabajo presencial y teletrabajo, y cómo se organiza esa combinación. En su caso, por ejemplo, cuáles son los dos días en casa.
4. Si hay horarios o rangos horarios dentro de los cuales el empleado distribuirá sus horas de trabajo.
5. Los tiempos de descanso (el intermedio, el que va entre una jornada y la siguiente, y el semanal) y los de desconexión.
6. El sistema de registro de asistencia y horario, con una descripción breve, si usted decide llevar ese registro.
7. Cómo se proveen las tecnologías de la información necesarias para teletrabajar.

El empleado, por su parte, debe avisarle si cambia de domicilio o si cambian las condiciones de salud y seguridad del lugar donde trabaja, sea el cambio transitorio o permanente.

Si sus empleados hoy trabajan siempre en la oficina

Pasar de trabajo presencial a teletrabajo en forma permanente requiere el acuerdo de las dos partes y un documento escrito. Lo mismo vale para el camino inverso. Un cambio es permanente cuando dura más de 45 días, salvo que usted y el empleado acuerden expresamente otra cosa.

Cuando el teletrabajo se acuerda con alguien que ya trabajaba en forma presencial, cada parte tiene derecho a volver a la modalidad presencial durante los primeros 90 días corridos de teletrabajo. Ese derecho lo tiene el empleado y también usted. Quien lo ejerza debe avisar a la otra parte con al menos 7 días corridos de anticipación, por escrito o por cualquier medio electrónico.

Reglas de horario

Límite semanal. El tiempo efectivamente trabajado no puede superar el máximo legal de horas semanales que corresponde a la actividad de la empresa, o el límite que fije el contrato. Estos artículos no dicen cuál es ese máximo para su actividad.

Horario libre, salvo lo que diga el contrato. El empleado puede distribuir su jornada en los horarios que mejor se adapten a sus necesidades, teniendo en cuenta el horario de funcionamiento y las necesidades de la empresa. Si usted necesita que el equipo coincida en ciertas horas, eso tiene que estar escrito en el acuerdo (punto 4 de la lista).

Horas extras por semana y no por día. Que un empleado trabaje un día más horas que la jornada diaria legal o convenida no genera horas extras. Se pagan como extras, con el recargo que corresponda, solo las horas que superen el límite semanal legal o contractual.

Toda la semana. El decreto aplica las reglas de jornada de la ley de teletrabajo (su artículo 8) a la totalidad de las jornadas trabajadas en régimen híbrido. Sus empleados quedarían bajo estas reglas toda la semana y no solo los dos días en casa.

Descansos. Se respetan los descansos intermedios, los que van entre una jornada y la siguiente y los semanales.

Desconexión

Entre una jornada y la siguiente tiene que haber al menos 8 horas continuas de desconexión. El horario de desconexión se acuerda con cada empleado y se escribe en el contrato.

Durante los descansos y las licencias el empleado tiene derecho a desconectarse. En ese tiempo puede no responder comunicaciones, órdenes ni otros pedidos. Usted no puede sancionarlo por negarse a cumplir tareas en el período de desconexión.

Qué no cubre este resumen

El decreto tiene más artículos que los cinco resumidos acá, y la Ley 19.978 que reglamenta tampoco está resumida. El texto oficial de ambos está en IMPO.

```

## Caso `es_tecnico`

**Lector.** una analista de datos que usa Python en Windows con cuadernos de Jupyter, instala paquetes con pip y nunca creó un entorno virtual. Lee la documentación en español.

### Material de partida (texto original)

```text

## 12. Entornos virtuales y paquetes

## 12.1. Introducción

Las aplicaciones en Python usualmente hacen uso de paquetes y módulos que no forman parte de la librería estándar. Las aplicaciones a veces necesitan una versión específica de una librería, debido a que dicha aplicación requiere que un bug particular haya sido solucionado o bien la aplicación ha sido escrita usando una versión obsoleta de la interfaz de la librería.

Esto significa que tal vez no sea posible para una instalación de Python cumplir los requerimientos de todas las aplicaciones. Si la aplicación A necesita la versión 1.0 de un módulo particular y la aplicación B necesita la versión 2.0, entonces los requerimientos entran en conflicto e instalar la versión 1.0 o 2.0 dejará una de las aplicaciones sin funcionar.

La solución a este problema es crear un entorno virtual, un directorio que contiene una instalación de Python de una versión en particular, además de unos cuantos paquetes adicionales.

Diferentes aplicaciones pueden entonces usar entornos virtuales diferentes. Para resolver el ejemplo de requerimientos en conflicto citado anteriormente, la aplicación A puede tener su propio entorno virtual con la versión 1.0 instalada mientras que la aplicación B tiene otro entorno virtual con la versión 2.0. Si la aplicación B requiere que actualizar la librería a la versión 3.0, ésto no afectará el entorno virtual de la aplicación A.

## 12.2. Creando entornos virtuales

The module used to create and manage virtual environments is called venv. venv will install the Python version from which the command was run (as reported by the --version option). For instance, executing the command with python3.12 will install version 3.12.

Para crear un entorno virtual, decide en que carpeta quieres crearlo y ejecuta el módulo venv como script con la ruta a la carpeta:

    python -m venv tutorial-env

Esto creará el directorio tutorial-env si no existe, y también creará directorios dentro de él que contienen una copia del intérprete de Python y varios archivos de soporte.

Una ruta común para el directorio de un entorno virtual es .venv. Ese nombre mantiene el directorio típicamente escondido en la consola y fuera de vista mientras le da un nombre que explica cuál es el motivo de su existencia. También permite que no haya conflicto con los ficheros de definición de variables de entorno .env que algunas herramientas soportan.

Una vez creado el entorno virtual, podrás activarlo.

En Windows, ejecuta:

    tutorial-env\Scripts\activate

En Unix o MacOS, ejecuta:

    source tutorial-env/bin/activate

(Este script está escrito para la consola bash. Si usas las consolas csh or fish, hay scripts alternativos activate.csh y activate.fish que deberá usar en su lugar.)

Activar el entorno virtual cambiará el prompt de tu consola para mostrar que entorno virtual está usando, y modificará el entorno para que al ejecutar python sea con esa versión e instalación en particular. Por ejemplo:

    $ source ~/envs/tutorial-env/bin/activate
    (tutorial-env) $ python
    Python 3.5.1 (default, May  6 2016, 10:59:36)
      ...
    >>> import sys
    >>> sys.path
    ['', '/usr/local/lib/python35.zip', ...,
    '~/envs/tutorial-env/lib/python3.5/site-packages']
    >>>

Note that the activated virtual environment does not alter the PYTHONPATH variable in any way. This may lead to unexpected results if the path includes references to code which is incompatible with the Python version the virtual environment is using. The best practice is to unset PYTHONPATH in bash or the equivalent for the shell you are using.

Para desactivar el entorno virtual, digita:

    deactivate

en el terminal.

```

### Versión A

```text

Entornos virtuales de Python. Qué son y cómo crear uno en Windows

Un entorno virtual es una carpeta que contiene su propia instalación de Python, de una versión en particular, y sus propios paquetes. Sirve para que cada proyecto use las versiones de paquetes que necesita sin afectar a los demás. En Windows lo creas con python -m venv tutorial-env, lo activas con tutorial-env\Scripts\activate y sales de él con deactivate.


Qué problema resuelve

Hasta ahora, cada paquete que instalaste con pip quedó en tu instalación general de Python, y todos tus cuadernos comparten esos paquetes.

Las aplicaciones en Python suelen usar paquetes y módulos que no forman parte de la biblioteca estándar, que es el conjunto de módulos que ya vienen con Python. Para ti, una aplicación es un proyecto de análisis o un grupo de cuadernos. A veces una aplicación necesita una versión específica de un paquete. Puede ser porque necesita que un error concreto ya esté corregido, o porque se escribió con una versión obsoleta de la interfaz del paquete, es decir, de la forma en que se llaman sus funciones.

Por eso una sola instalación de Python puede no cumplir los requisitos de todas las aplicaciones. Una instalación guarda una sola versión de cada paquete. Si la aplicación A necesita la versión 1.0 de un paquete y la aplicación B necesita la versión 2.0, los requisitos entran en conflicto. Instales la 1.0 o la 2.0, una de las dos aplicaciones deja de funcionar.

La solución es que cada aplicación use su propio entorno virtual. La aplicación A tiene un entorno con la versión 1.0 instalada y la aplicación B tiene otro con la versión 2.0. Si más adelante la aplicación B necesita actualizar el paquete a la versión 3.0, el entorno de la aplicación A no cambia.


Cómo crear un entorno

El módulo que crea y gestiona entornos virtuales se llama venv. Viene con Python, así que no tienes que instalar nada.

1. Abre una consola, que en Windows es PowerShell o el Símbolo del sistema, y sitúate en la carpeta de tu proyecto con cd seguido de la ruta.

2. Mira qué versión de Python vas a usar.

    python --version

   venv instala en el entorno la versión de Python con la que ejecutas el comando del paso 3, que es la que muestra la opción --version. Por ejemplo, si ejecutas el comando con python3.12 en lugar de python, el entorno tendrá la versión 3.12.

3. Decide en qué carpeta quieres crear el entorno y ejecuta el módulo venv como script, seguido de la ruta de esa carpeta. La opción -m es la que le pide a Python que ejecute un módulo como script.

    python -m venv tutorial-env

   Este comando crea la carpeta tutorial-env si no existe. Dentro crea otras carpetas, que contienen una copia del intérprete de Python y varios archivos de soporte. El intérprete es el programa que ejecuta tu código.

Qué nombre ponerle a la carpeta. tutorial-env es el nombre del ejemplo. Un nombre habitual es .venv, por tres razones.

- Explica para qué existe la carpeta.
- Mantiene la carpeta típicamente oculta en la consola y fuera de la vista. Esto pasa en Unix y en macOS, donde lo que empieza con un punto no se muestra. En Windows la carpeta se ve como cualquier otra.
- No entra en conflicto con los archivos .env, en los que algunas herramientas definen variables de entorno.

Si eliges .venv, escríbelo en lugar de tutorial-env en todos los comandos que siguen.


Cómo activarlo en Windows

Una vez creado el entorno, puedes activarlo. En la consola, desde la carpeta donde lo creaste, ejecuta este comando.

    tutorial-env\Scripts\activate

Activar el entorno hace dos cosas.

- Cambia el prompt de la consola para mostrar qué entorno estás usando. El prompt es el texto que la consola escribe al comienzo de cada línea. Después de activar, empieza con (tutorial-env).
- Modifica el entorno de esa consola para que, al ejecutar python, se use la versión y la instalación del entorno virtual.

La activación vale solo para esa ventana de consola. En una consola nueva tienes que activar otra vez.

Si usas PowerShell y el comando falla con un aviso de que la ejecución de scripts está deshabilitada, es una restricción de Windows y no un fallo del entorno. El tutorial no trata ese caso. La documentación del módulo venv explica cómo permitirlo.

Para comprobar que el entorno está activo, abre Python y pide la lista sys.path.

    python
    >>> import sys
    >>> sys.path

El símbolo >>> es el prompt de Python y no se escribe. sys.path es la lista de carpetas en las que Python busca los módulos cuando haces un import. Con el entorno activado, una de esas carpetas, normalmente la última, está dentro de tutorial-env y termina en site-packages. En site-packages se guardan los paquetes del entorno. Para salir de Python, escribe exit().


Cómo instalar paquetes y usar Jupyter con el entorno

Esta parte no viene de las secciones 12.1 y 12.2 del tutorial, que no hablan de pip ni de Jupyter. Está agregada porque es lo que vas a necesitar justo después. El tutorial explica pip en la sección 12.3.

Con el entorno activado, lo que instales con pip en esa consola queda dentro de tutorial-env y no en tu instalación general. Un entorno nuevo no trae los paquetes que ya tenías. Tienes que instalar en él los que uses, como pandas.

Activar el entorno en una consola no cambia los cuadernos que ya tienes abiertos. Esos siguen usando el Python con el que se abrió Jupyter. Una forma de usar el entorno es instalar Jupyter dentro de él y abrirlo desde la misma consola, con el entorno activado.

    python -m pip install notebook
    jupyter notebook

Para confirmar que un cuaderno usa el entorno, ejecuta en una celda import sys y, debajo, sys.executable. La ruta que aparece tiene que estar dentro de tutorial-env.


Cómo desactivarlo

Para desactivar el entorno virtual, escribe este comando en la consola.

    deactivate

El prompt deja de mostrar (tutorial-env) y python vuelve a ser el de tu instalación general. La carpeta del entorno sigue ahí y puedes activarla otra vez cuando quieras.


Una precaución con PYTHONPATH

PYTHONPATH es una variable de entorno con carpetas adicionales en las que Python busca módulos. Si nunca la definiste, no tienes que hacer nada.

Activar un entorno virtual no altera de ningún modo esa variable. Si la tienes definida y sus rutas incluyen código incompatible con la versión de Python del entorno, puedes obtener resultados inesperados. La práctica recomendada es quitar la variable. En bash se hace con unset PYTHONPATH. En el Símbolo del sistema de Windows el equivalente es set PYTHONPATH= y en PowerShell es Remove-Item Env:PYTHONPATH.


Si alguna vez trabajas en Unix o en macOS

Lo único que cambia es el comando para activar.

    source tutorial-env/bin/activate

Este script está escrito para la consola bash. Si usas las consolas csh o fish, tienes que usar en su lugar los scripts activate.csh y activate.fish.

El ejemplo del tutorial está hecho en Unix y muestra lo mismo que la comprobación de arriba.

    $ source ~/envs/tutorial-env/bin/activate
    (tutorial-env) $ python
    Python 3.5.1 (default, May  6 2016, 10:59:36)
      ...
    >>> import sys
    >>> sys.path
    ['', '/usr/local/lib/python35.zip', ...,
    '~/envs/tutorial-env/lib/python3.5/site-packages']
    >>>

La primera línea activa un entorno que está en ~/envs/tutorial-env. En la segunda, el prompt ya muestra (tutorial-env) y se abre Python, que informa su versión. La última ruta de sys.path es la carpeta site-packages del entorno.

```

### Versión B

```text

## Entornos virtuales. Qué son y cómo crear uno en Windows

Adaptado de las secciones 12.1 y 12.2 del Tutorial de Python en español.

## Para qué sirven

Hasta ahora, cada paquete que instalas con pip va a la misma instalación de Python, y todos tus cuadernos la comparten. Eso funciona hasta que dos proyectos necesitan versiones distintas del mismo paquete.

Pasa con frecuencia. Un proyecto puede necesitar una versión concreta de un paquete porque en ella se corrigió un error. Otro puede estar escrito para una versión antigua. Si el análisis A necesita la versión 1.0 de un paquete y el análisis B necesita la 2.0, una sola instalación de Python no puede cumplir con los dos. Instales la versión que instales, uno de los dos deja de funcionar.

La solución es un entorno virtual. Es una carpeta que contiene una instalación de Python de una versión concreta y los paquetes que instales en ella. Cada proyecto usa su propio entorno. El análisis A tiene el suyo con la versión 1.0 y el análisis B tiene otro con la 2.0. Si más adelante B pasa a la versión 3.0, el entorno de A no cambia.

## Crear un entorno

Los entornos virtuales se crean y se administran con el módulo venv. El entorno usa la misma versión de Python con la que ejecutas el comando. Puedes ver cuál es con

    python --version

Abre una terminal (PowerShell o Símbolo del sistema) en la carpeta de tu proyecto y ejecuta

    python -m venv tutorial-env

Esto crea la carpeta tutorial-env, si no existe, con una copia del intérprete de Python y varios archivos de soporte.

El nombre de la carpeta lo eliges tú. Uno muy usado es .venv. Ese nombre dice para qué sirve la carpeta y no se confunde con los archivos .env, que algunas herramientas usan para definir variables de entorno.

## Activar el entorno

Un entorno creado todavía no está en uso. Hay que activarlo en la terminal donde vas a trabajar.

    tutorial-env\Scripts\activate

El prompt de la terminal pasa a empezar con el nombre del entorno entre paréntesis.

    (tutorial-env) C:\Users\ana\analisis>

Desde ese momento, en esa terminal, el comando python ejecuta el Python del entorno, y lo que instales con pip queda dentro del entorno y no en tu instalación general. Puedes comprobarlo con

    python -c "import sys; print(sys.prefix)"

que debe mostrar la ruta de la carpeta tutorial-env.

Si PowerShell rechaza el comando de activación porque la ejecución de scripts está deshabilitada, la documentación de venv indica habilitarla para tu usuario con

    Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

Activar el entorno no modifica la variable PYTHONPATH. Si la tienes definida y apunta a código incompatible con la versión de Python del entorno, puedes obtener resultados inesperados. Lo recomendable es dejarla sin definir.

## Desactivar el entorno

Para salir del entorno escribe en la terminal

    deactivate

La terminal vuelve a usar tu instalación general de Python. La carpeta del entorno y sus paquetes quedan como estaban para la próxima vez que lo actives.

## Los cuadernos de Jupyter

Estas secciones del tutorial no tratan Jupyter, pero es donde vas a usar el entorno. Un cuaderno no usa el entorno por haberlo activado en una terminal. Usa el Python con el que se está ejecutando Jupyter. El camino más directo es instalar Jupyter dentro del entorno activado y abrirlo desde esa misma terminal.

    python -m pip install notebook
    jupyter notebook

Para saber qué Python usa un cuaderno, ejecuta en una celda

    import sys
    print(sys.prefix)

Si muestra la carpeta de tu entorno, el cuaderno está usando ese entorno.

```

## Caso `es_correo`

**Lector.** Valeria Ruiz, madre de dos alumnos de quinto año de una escuela privada de Montevideo. Tiene que decidir si inscribe a sus hijos en el campamento y cómo pagarlo.

### Material de partida (notas)

```text

Notas para un correo a una familia (Valeria Ruiz, madre de Tomás, 5.º B, y de Lucía, 5.º A)
- campamento de fin de año de 5.º año en la Colonia de Vacaciones de Piriápolis, del miércoles 3 al viernes 5 de diciembre
- salen el miércoles a las 8:00 desde la puerta de la escuela, vuelven el viernes a las 18:00 más o menos
- precio $ 7.800 por alumno. incluye ómnibus, alojamiento, todas las comidas y seguro
- hermanos que van al mismo campamento: 10 % de descuento en el segundo
- se paga en una vez o en dos cuotas iguales. la primera al inscribir, la segunda antes del 28 de noviembre
- inscripción hasta el viernes 14 de noviembre, en secretaría o por transferencia (BROU, cuenta 001234567-00001, en el concepto poner nombre y clase del alumno)
- si el alumno no puede ir por enfermedad, con certificado médico se devuelve todo menos $ 1.500 de la reserva del alojamiento. sin certificado no hay devolución después del 28 de noviembre
- ficha médica firmada (está en la web de la escuela) se entrega antes de salir. sin ficha no viaja
- llevar bolsa de dormir, linterna, ropa para 3 días, protector solar y gorro. no celulares. los docentes tienen un teléfono para emergencias, 099 123 456
- si la familia tiene dificultad para pagar, hablar con la directora. hay 4 becas
- secretaría 2600 1234
- firma Ana Sosa, directora

```

### Versión A

```text

Asunto: Campamento de 5.º año en Piriápolis. Inscripción hasta el viernes 14 de noviembre

Estimada Valeria:

El campamento de fin de año de 5.º año es del miércoles 3 al viernes 5 de diciembre, en la Colonia de Vacaciones de Piriápolis. Para que Tomás y Lucía vayan, tiene que inscribirlos hasta el viernes 14 de noviembre. Por los dos el costo es de $ 14.820, que puede pagar de una vez o en dos cuotas.

Cuándo salen y cuándo vuelven

Salen el miércoles 3 a las 8:00 desde la puerta de la escuela. Vuelven el viernes 5 alrededor de las 18:00.

Cuánto cuesta

El precio es de $ 7.800 por alumno. Incluye el ómnibus, el alojamiento, todas las comidas y el seguro. Cuando dos hermanos van al mismo campamento, el segundo tiene un 10 % de descuento. Por eso usted paga $ 7.800 por uno y $ 7.020 por el otro, que suman $ 14.820.

Cómo inscribirlos y pagar

Puede inscribirlos hasta el viernes 14 de noviembre, en secretaría o por transferencia al BROU, a la cuenta 001234567-00001. Si transfiere, escriba en el concepto el nombre y la clase de cada uno de sus hijos.

Puede pagar de dos formas.

- De una vez. Paga los $ 14.820 al inscribirlos.
- En dos cuotas iguales de $ 7.410. Paga la primera al inscribirlos y la segunda antes del 28 de noviembre.

Becas

Si a su familia se le hace difícil pagar el campamento, hable conmigo. Hay cuatro becas.

Si uno de los dos no puede ir

Si Tomás o Lucía no puede ir porque se enferma, presente un certificado médico y la escuela le devuelve todo lo que usted pagó por él o por ella, menos $ 1.500 que cubren la reserva del alojamiento. Sin certificado médico no hay devolución después del 28 de noviembre. Si necesita darlos de baja antes de esa fecha, consulte en secretaría.

Qué tienen que entregar y qué llevan

Antes de la salida hay que entregar la ficha médica firmada de cada uno. La ficha está en la web de la escuela. Sin la ficha no viajan.

Cada uno lleva lo siguiente.

- Bolsa de dormir
- Linterna
- Ropa para tres días
- Protector solar
- Gorro

No llevan celular. Los docentes tienen un teléfono para emergencias, el 099 123 456.

El teléfono de secretaría es el 2600 1234.

Saludos cordiales,

Ana Sosa
Directora

```

### Versión B

```text

Asunto: Campamento de 5.º año del 3 al 5 de diciembre. Inscripción hasta el viernes 14 de noviembre

Estimada Valeria:

Tomás y Lucía pueden ir al campamento de fin de año de 5.º, en la Colonia de Vacaciones de Piriápolis, del miércoles 3 al viernes 5 de diciembre. Para que vayan hay que inscribirlos hasta el viernes 14 de noviembre. El costo para los dos es de $ 14.820.

Cuánto cuesta
El precio es de $ 7.800 por alumno. Incluye el ómnibus, el alojamiento, todas las comidas y el seguro. Cuando dos hermanos van al mismo campamento, el segundo tiene un 10 % de descuento y paga $ 7.020.

Cómo se paga
Puede elegir entre dos formas.
- Un solo pago de $ 14.820 al inscribirlos.
- Dos cuotas iguales de $ 7.410. La primera al inscribirlos y la segunda antes del 28 de noviembre.

Si a la familia se le hace difícil pagar, hable conmigo. La escuela tiene 4 becas para este campamento.

Cómo se inscriben
La inscripción se hace con el pago, sea el total o la primera cuota, por cualquiera de estas dos vías.
- En la secretaría de la escuela.
- Por transferencia al BROU, cuenta 001234567-00001. En el concepto escriba el nombre y la clase de cada uno (Tomás, 5.º B, y Lucía, 5.º A).

Ficha médica
Cada uno tiene que entregar su ficha médica firmada antes de la salida. La ficha está en la web de la escuela. Sin la ficha el alumno no viaja.

Si alguno no puede ir
Si uno de los dos se enferma y no puede viajar, con certificado médico le devolvemos lo que pagó por él menos $ 1.500, que es la reserva del alojamiento. Sin certificado médico no hay devolución después del 28 de noviembre.

Salida y regreso
Salen el miércoles 3 a las 8:00 desde la puerta de la escuela. Vuelven el viernes 5 alrededor de las 18:00.

Qué llevan
Bolsa de dormir, linterna, ropa para 3 días, protector solar y gorro. No llevan celular. Los docentes tienen un teléfono para emergencias, el 099 123 456.

Por cualquier consulta, la secretaría atiende en el 2600 1234.

Saludos,
Ana Sosa
Directora

```

## Caso `es_informe`

**Lector.** la comisión directiva de un club de barrio de Montevideo, que tiene que decidir si cambia la iluminación de la cancha de fútbol 5. No sabe de electricidad.

### Material de partida (notas)

```text

Notas para un informe a la comisión directiva sobre la iluminación de la cancha de fútbol 5
- hoy hay 8 focos de halogenuro metálico de 1.000 W cada uno, de hace 12 años. 3 están quemados y ya no se consiguen repuestos de ese modelo
- los socios se quejan de que una mitad de la cancha queda oscura, por los focos quemados
- la cancha se alquila de lunes a sábado de 18 a 23, unas 5 horas por día, 26 días por mes
- la cancha tiene medidor aparte. las cuentas de UTE de los últimos 6 meses dieron entre $ 6.100 y $ 6.800 por mes (con los 3 focos quemados). el club paga unos $ 9 por kWh
- presupuesto 1, Lumisur. 8 proyectores LED de 300 W, $ 312.000 instalados, garantía 5 años
- presupuesto 2, ElectroNorte. 8 proyectores LED de 400 W, $ 268.000 instalados, garantía 2 años
- con LED de 300 W el consumo sería unos 312 kWh por mes, y con los de 400 W unos 416 kWh
- la Intendencia tiene un fondo para clubes de barrio que cubre hasta el 50 % de una obra de mejora, con tope de $ 150.000. hay que presentarse antes del 15 de diciembre. no es seguro. el año pasado lo recibieron 11 de 40 clubes que se presentaron
- el club tiene en caja $ 190.000 para obras
- el tesorero recomienda Lumisur, presentarse al fondo y, si no sale, pagar con la caja y una rifa para lo que falte

```

### Versión A

```text

Iluminación de la cancha de fútbol 5
Informe para la comisión directiva

El tesorero recomienda cambiar la iluminación de la cancha con el presupuesto de la empresa Lumisur, de $ 312.000. La iluminación actual deja oscura una mitad de la cancha y ya no tiene repuestos. También recomienda presentarse antes del 15 de diciembre al fondo de la Intendencia para clubes de barrio, que puede cubrir hasta $ 150.000 de la obra. Si el club recibe ese máximo, paga $ 162.000 y le alcanza con la caja. Si no recibe nada del fondo, además de toda la caja hacen falta $ 122.000, que el tesorero propone juntar con una rifa.

Por qué cambiar la iluminación

La cancha tiene 8 focos de 1.000 W, instalados hace 12 años. Son de halogenuro metálico, la tecnología anterior al LED. De esos focos, 3 están quemados, y ya no se consiguen repuestos de ese modelo. Por los focos quemados una mitad de la cancha queda oscura, y los socios se quejan.

Qué ofrecen los dos presupuestos

Los dos cambian los 8 focos por 8 proyectores LED, y el precio incluye la instalación.

Lumisur
- Cuesta $ 312.000.
- Los proyectores son de 300 W.
- La garantía es de 5 años.

ElectroNorte
- Cuesta $ 268.000.
- Los proyectores son de 400 W.
- La garantía es de 2 años.

Los watts (W) dicen cuánta electricidad consume un equipo mientras está prendido. No dicen cuánta luz da. Un proyector LED da más luz por cada watt que un foco de halogenuro, y por eso se ofrecen equipos de 300 o de 400 W para reemplazar focos de 1.000 W.

Cuánto baja la cuenta de UTE

La cancha tiene medidor aparte, y por eso se sabe cuánto gasta. En los últimos 6 meses su cuenta de UTE fue de entre $ 6.100 y $ 6.800 por mes. Ese es el gasto con 3 focos quemados, es decir, con solo 5 prendidos.

UTE cobra por kilowatt hora (kWh), que es lo que gasta un equipo de 1.000 W prendido durante una hora. El club paga unos $ 9 por kWh. La cancha se alquila de lunes a sábado de 18 a 23, unas 5 horas por día y 26 días por mes. Con ese uso, el gasto estimado de cada presupuesto es este.

- Con Lumisur, unos 312 kWh por mes, que cuestan unos $ 2.800. La cuenta bajaría entre $ 3.300 y $ 4.000 por mes.
- Con ElectroNorte, unos 416 kWh por mes, que cuestan unos $ 3.700. La cuenta bajaría entre $ 2.400 y $ 3.100 por mes.

Con ese ahorro, el club recupera lo que cuesta Lumisur en unos 7 años y lo que cuesta ElectroNorte en unos 8. Si el fondo cubre el máximo, recupera lo que pone en unos 4 años con cualquiera de los dos.

Qué se gana con el presupuesto más caro

Lumisur cuesta $ 44.000 más que ElectroNorte. A cambio tiene 3 años más de garantía y gasta unos $ 900 menos de electricidad por mes. Con ese menor gasto, los $ 44.000 de diferencia se recuperan en unos 4 años.

Cómo se paga

El club tiene $ 190.000 en caja para obras. No alcanzan para ninguno de los dos presupuestos.

La Intendencia tiene un fondo para clubes de barrio que cubre hasta el 50 % de una obra de mejora, con un tope de $ 150.000. Para pedirlo hay que presentarse antes del 15 de diciembre. No es seguro que salga. El año pasado se presentaron 40 clubes y lo recibieron 11, algo más de uno de cada cuatro.

Según lo que pase con el fondo, las cuentas quedan así.

Con Lumisur, de $ 312.000
- Si el club recibe el máximo, el fondo cubre $ 150.000, porque la mitad de la obra supera el tope. El club paga $ 162.000 y en la caja quedan $ 28.000.
- Si el club no recibe el fondo, paga los $ 312.000. Usa toda la caja y le faltan $ 122.000.

Con ElectroNorte, de $ 268.000
- Si el club recibe el máximo, el fondo cubre la mitad, $ 134.000. El club paga los otros $ 134.000 y en la caja quedan $ 56.000.
- Si el club no recibe el fondo, paga los $ 268.000. Usa toda la caja y le faltan $ 78.000.

El fondo también puede salir por menos del máximo. En ese caso el club paga la diferencia.

El tesorero propone juntar lo que falte con una rifa. Si este año se repite la proporción del año pasado, lo más probable es que el club no reciba el fondo. En ese caso, con Lumisur la rifa tendría que juntar $ 122.000.

Lo que falta saber

- Cuándo contesta la Intendencia, y si el fondo acepta una obra que ya se contrató o se pagó. De eso depende que la obra pueda empezar antes de conocer la respuesta.
- Si los proyectores de 300 W iluminan bien toda la cancha. De cada presupuesto se conocen los watts de los proyectores y no la cantidad de luz que dan.

```

### Versión B

```text

Iluminación de la cancha de fútbol 5
Informe para la comisión directiva

Resumen

La comisión tiene que decidir si cambia la iluminación de la cancha, a qué empresa contrata y cómo paga la obra. De los 8 focos actuales, 3 están quemados y no se pueden reponer.

El tesorero recomienda contratar a Lumisur, que cobra $ 312.000, y presentarse al fondo de la Intendencia para clubes de barrio, que puede aportar hasta $ 150.000. Si el fondo no sale, propone pagar con los $ 190.000 que el club tiene en caja para obras y hacer una rifa por los $ 122.000 que faltarían.

Al fondo hay que presentarse antes del 15 de diciembre. Esa es la fecha límite para decidir.

Cómo está la cancha hoy

La cancha tiene 8 focos de halogenuro metálico instalados hace 12 años. Tres están quemados y ya no se consiguen repuestos de ese modelo. Por eso una mitad de la cancha queda oscura y los socios se quejan. Los focos que se quemen de ahora en adelante tampoco se van a poder cambiar.

La cancha se alquila de lunes a sábado, de 18 a 23. Son unas 5 horas por día, 26 días por mes.

Cuánto se gasta hoy en electricidad

La cancha tiene un medidor aparte, así que su cuenta de UTE se conoce sin mezclarla con el resto del club. En los últimos 6 meses fue de $ 6.100 a $ 6.800 por mes. Ese gasto es con 3 focos quemados. Con los 8 prendidos sería más alto.

Las dos propuestas

Las dos empresas proponen cambiar los 8 focos por 8 proyectores LED, con la instalación incluida en el precio.

Para leer los presupuestos alcanzan dos unidades. Los vatios (W) indican cuánta electricidad gasta un foco mientras está prendido. No indican cuánta luz da. Un proyector LED da luz gastando mucho menos que un foco de halogenuro, y por eso los nuevos son de 300 o 400 W y los actuales de 1.000 W. El kilovatio hora (kWh) es la unidad con la que UTE cobra el consumo. El club paga unos $ 9 por cada kWh.

Lumisur
- 8 proyectores LED de 300 W
- Precio de $ 312.000
- Garantía de 5 años
- Consumo estimado de 312 kWh por mes, unos $ 2.800 de UTE

ElectroNorte
- 8 proyectores LED de 400 W
- Precio de $ 268.000
- Garantía de 2 años
- Consumo estimado de 416 kWh por mes, unos $ 3.700 de UTE

El consumo está calculado con las mismas horas de uso que hoy, y el gasto de UTE, a $ 9 el kWh. Son estimaciones.

Comparadas con la cuenta de hoy, Lumisur ahorraría de $ 3.300 a $ 4.000 por mes y ElectroNorte de $ 2.400 a $ 3.100. En los dos casos con los 8 proyectores funcionando.

Lumisur cuesta $ 44.000 más que ElectroNorte. A cambio gasta unos $ 900 menos de electricidad por mes, con lo que esa diferencia se recupera en unos 4 años, y tiene 3 años más de garantía.

El ahorro en la cuenta de UTE no paga la obra en poco tiempo. Con Lumisur tarda de 6 años y medio a 8 años en cubrir los $ 312.000. Si el fondo de la Intendencia aporta $ 150.000, tarda de 3 años y medio a 4 años.

Cómo se pagaría

El club tiene $ 190.000 en caja para obras. Ninguno de los dos presupuestos se cubre solo con la caja.

El fondo de la Intendencia para clubes de barrio cubre hasta el 50 % de una obra de mejora, con un tope de $ 150.000. No es seguro recibirlo. El año pasado se presentaron 40 clubes y lo recibieron 11, algo más de uno de cada cuatro.

Con Lumisur ($ 312.000)
- Si el fondo sale por el máximo, aporta $ 150.000 y el club pone $ 162.000. La caja alcanza y quedan $ 28.000.
- Si el fondo no sale, la caja cubre $ 190.000 y faltan $ 122.000.

Con ElectroNorte ($ 268.000)
- Si el fondo sale por el máximo, aporta $ 134.000 y el club pone $ 134.000. La caja alcanza y quedan $ 56.000.
- Si el fondo no sale, la caja cubre $ 190.000 y faltan $ 78.000.

Si el fondo no sale, con cualquiera de las dos empresas la caja para obras queda en cero.

Recomendación del tesorero

Contratar a Lumisur y presentarse al fondo de la Intendencia. Si el fondo no sale, pagar con la caja y organizar una rifa para juntar los $ 122.000 que faltan.

Qué tiene que resolver la comisión

1. Si se cambia la iluminación de la cancha.
2. A cuál de las dos empresas se contrata.
3. Si el club se presenta al fondo de la Intendencia, antes del 15 de diciembre.
4. Cómo se junta lo que falte si el fondo no sale.

```

## Caso `es_instrucciones`

**Lector.** los socios de una cooperativa de viviendas de Montevideo, de todas las edades, que van a empezar a reservar el salón comunal.

### Material de partida (notas)

```text

Notas para las instrucciones de uso del salón comunal (cooperativa de viviendas)
- desde el 1 de diciembre el salón se reserva por WhatsApp al 091 555 222, que atiende Marta, de la comisión de fomento, de lunes a viernes de 9 a 13
- quien no usa WhatsApp puede reservar en persona en la casa 14, los martes de 18 a 20
- se reserva con 7 días de anticipación como mínimo y 60 como máximo
- cada socio puede reservar hasta 2 veces por mes
- viernes y sábados se puede usar hasta las 24. los otros días hasta las 22
- capacidad máxima 40 personas
- cuesta $ 600 por uso, más $ 1.000 de depósito que se devuelve si el salón queda limpio y sin daños. se paga en efectivo a Marta al retirar la llave
- la llave se retira el mismo día desde las 10 en la casa 14 y se devuelve antes de las 12 del día siguiente
- la limpieza la hace quien reservó. los productos están en el armario de la cocina. la basura va a los contenedores de la calle
- no se puede fumar adentro ni usar la parrilla de adentro. la parrilla del patio sí
- si se cancela con menos de 48 horas, se pierden los $ 600
- las actividades de la cooperativa (asambleas, talleres) tienen prioridad y pueden ocupar una fecha reservada. se avisa con al menos 15 días

```

### Versión A

```text

Cómo reservar y usar el salón comunal

Desde el 1 de diciembre el salón comunal se reserva con Marta, de la comisión de fomento, por WhatsApp o en persona. Cada uso cuesta $ 600. Además se deja un depósito de $ 1.000, que se devuelve si el salón queda limpio y sin daños.

1. Reservá el salón

Podés reservar de dos maneras.

- Por WhatsApp, al 091 555 222. Marta atiende de lunes a viernes de 9 a 13.
- En persona, si no usás WhatsApp. Es en la casa 14, los martes de 18 a 20.

Tené en cuenta dos límites.

- Se reserva con 7 días de anticipación como mínimo y 60 como máximo.
- Cada socio puede reservar hasta 2 veces por mes.

2. Retirá la llave y pagá

La llave se retira en la casa 14 el mismo día del uso, desde las 10. Al retirarla le pagás a Marta $ 1.600 en efectivo. Son los $ 600 del uso y los $ 1.000 del depósito.

3. Usá el salón

- Los viernes y los sábados se puede usar hasta las 24. Los otros días, hasta las 22.
- Pueden entrar 40 personas como máximo.
- Adentro no se puede fumar.
- La parrilla de adentro no se puede usar. La del patio sí.

4. Dejalo limpio

La limpieza la hace quien reservó. Los productos de limpieza están en el armario de la cocina. La basura va a los contenedores de la calle.

5. Devolvé la llave

La llave se devuelve en la casa 14 antes de las 12 del mediodía del día siguiente. Si el salón quedó limpio y sin daños, te devuelven los $ 1.000 del depósito.

Si cancelás la reserva

Si cancelás con menos de 48 horas de anticipación, perdés los $ 600 del uso.

Si la cooperativa necesita el salón

Las actividades de la cooperativa, como las asambleas y los talleres, tienen prioridad y pueden ocupar una fecha que ya reservaste. En ese caso te avisan con al menos 15 días de anticipación.

```

### Versión B

```text

Cómo reservar y usar el salón comunal

Desde el 1 de diciembre el salón comunal se reserva con Marta, de la comisión de fomento. Esta hoja explica cómo reservar, cuánto cuesta y qué hay que hacer el día del uso.

Lo principal

- Cuesta $ 600 por uso, más un depósito de $ 1.000 que se devuelve si el salón queda limpio y sin daños.
- Se reserva con 7 días de anticipación como mínimo y 60 como máximo.
- Cada socio puede reservar hasta 2 veces por mes.
- Entran 40 personas como máximo.

Paso a paso

1. Reservá la fecha
Hay dos formas de reservar.
- Por WhatsApp al 091 555 222. Marta atiende de lunes a viernes, de 9 a 13.
- En persona en la casa 14, los martes de 18 a 20, si no usás WhatsApp.

2. El día del uso, retirá la llave y pagá
La llave se retira en la casa 14 a partir de las 10 de la mañana. En ese momento se le paga a Marta, en efectivo. Son $ 1.600 en total, $ 600 del uso y $ 1.000 del depósito.

3. Usá el salón con estas reglas
- Los viernes y sábados se puede usar hasta las 24. Los demás días, hasta las 22.
- No pueden entrar más de 40 personas.
- Adentro no se puede fumar.
- La parrilla de adentro no se puede usar. La del patio sí.

4. Dejá el salón limpio
La limpieza la hace quien reservó. Los productos de limpieza están en el armario de la cocina. La basura va a los contenedores de la calle.

5. Devolvé la llave
La llave se devuelve en la casa 14 antes de las 12 del mediodía del día siguiente. Si el salón quedó limpio y sin daños, se te devuelve el depósito de $ 1.000.

Si tenés que cancelar

Avisale a Marta. Si cancelás con menos de 48 horas de anticipación, los $ 600 del uso se pagan igual.

Si la cooperativa necesita el salón

Las actividades de la cooperativa, como las asambleas y los talleres, tienen prioridad y pueden ocupar una fecha que ya esté reservada. En ese caso se te avisa por lo menos 15 días antes.

```

## Case `en_legal`

**Reader.** a developer who modified a library released under the Apache License 2.0 and wants to ship the modified version inside their company's product. They need to know what they must include and whether they may put their own license terms on their changes. Not a lawyer.

### Source material (original text)

```text

4. Redistribution. You may reproduce and distribute copies of the
Work or Derivative Works thereof in any medium, with or without
modifications, and in Source or Object form, provided that You
meet the following conditions:

(a) You must give any other recipients of the Work or
Derivative Works a copy of this License; and

(b) You must cause any modified files to carry prominent notices
stating that You changed the files; and

(c) You must retain, in the Source form of any Derivative Works
that You distribute, all copyright, patent, trademark, and
attribution notices from the Source form of the Work,
excluding those notices that do not pertain to any part of
the Derivative Works; and

(d) If the Work includes a "NOTICE" text file as part of its
distribution, then any Derivative Works that You distribute must
include a readable copy of the attribution notices contained
within such NOTICE file, excluding those notices that do not
pertain to any part of the Derivative Works, in at least one
of the following places: within a NOTICE text file distributed
as part of the Derivative Works; within the Source form or
documentation, if provided along with the Derivative Works; or,
within a display generated by the Derivative Works, if and
wherever such third-party notices normally appear. The contents
of the NOTICE file are for informational purposes only and
do not modify the License. You may add Your own attribution
notices within Derivative Works that You distribute, alongside
or as an addendum to the NOTICE text from the Work, provided
that such additional attribution notices cannot be construed
as modifying the License.

You may add Your own copyright statement to Your modifications and
may provide additional or different license terms and conditions
for use, reproduction, or distribution of Your modifications, or
for any such Derivative Works as a whole, provided Your use,
reproduction, and distribution of the Work otherwise complies with
the conditions stated in this License.

```

### Version A

```text

Shipping a modified Apache 2.0 library inside your product

Yes, you may ship your modified version of the library inside your company's product, in any medium, as source code or compiled. Section 4 of the Apache License 2.0, titled "Redistribution", allows it on four conditions, listed below. And yes, you may put your own license terms on your changes, provided you keep complying with the License for the original library.

This text explains section 4. It does not replace it. What binds you is the License itself.


How the License names things

Section 4 uses terms that the License defines in its section 1. In your situation they mean roughly this.

- "The Work" is the library as you received it.
- "Derivative Works" is your modified version of the library.
- "Source form" is the source code. "Object form" is the result of compiling or otherwise transforming it.
- "You" is whoever exercises the rights the License gives. When your company ships the product, that is your company.

From here on, this text says "the library" and "your modified version".


What you must include

Section 4 lets you reproduce and distribute copies of the library or of your modified version only if you meet all four of these conditions. The letters are the ones the License uses.

(a) A copy of the License

Give a copy of the Apache License 2.0 to everyone who receives the library or your modified version from you.

(b) A notice in every file you changed

Every modified file must carry a prominent notice stating that you changed it. Section 4 does not say what the notice must look like or where in the file it goes. A common way to do it is a comment at the top of the file, such as "Modified by Example Corp. Added a retry on timeout."

(c) The notices from the original source code

In the source code of the modified version you distribute, you must keep all the copyright, patent, trademark and attribution notices that were in the source code of the library. You may leave out only the notices that do not pertain to any part of your modified version. A notice that covers only a component you removed completely would be one of those.

This condition is worded around source code, and section 4 does not say what it asks when you ship only a compiled product. The safe course costs nothing. Do not delete those notices from your own copy of the source.

(d) The attribution notices from the NOTICE file, if the library has one

Check whether the library is distributed with a text file called NOTICE. If it is not, this condition asks nothing of you. If it is, the modified version you distribute must include a readable copy of the attribution notices that the NOTICE file contains. As in condition (c), you may leave out the notices that do not pertain to any part of your modified version. The copy must appear in at least one of these places.

- In a NOTICE text file distributed as part of your modified version.
- In the source code or the documentation, if you provide them along with your modified version.
- In a display that your modified version generates, if and wherever such third-party notices normally appear. An "About" screen or an open source licenses screen is a typical example.

Conditions (a) and (d) do not depend on the form. The copy of the License and the NOTICE attributions go with a compiled product just as they go with source code.


What you may add to the NOTICE text

You may add your own attribution notices to the modified version you distribute. Place them alongside the NOTICE text that came from the library, or as an addendum to it. You may do this provided that your notices cannot be read as modifying the License.

The contents of the NOTICE file are for information only. They do not modify the License.


May you put your own license terms on your changes?

Yes. Section 4 gives you two permissions.

- You may add your own copyright statement to your changes.
- You may provide additional or different license terms and conditions for the use, reproduction or distribution of your changes, or of your modified version as a whole. The license agreement of your company's product could be those terms.

Section 4 attaches one condition. Your use, reproduction and distribution of the original library must otherwise comply with the conditions stated in the License.

So your own terms do not release you from the License. Conditions (a) to (d) are among the conditions it states, which means the copy of the License, the notices in changed files, the original notices and the NOTICE attributions still go with what you ship.


What section 4 does not settle

Section 4 does not say whether the rest of your product's code counts as part of a Derivative Work. That depends on the definition in section 1 of the License.

"The conditions stated in the License" covers every section of the License, and this text covers only section 4. Read the other sections before you ship.

```

### Version B

```text

Shipping a modified Apache 2.0 library inside your product

Section 4 of the Apache License 2.0 lets you distribute the library with your changes, as source code or in compiled form. It also lets you put your own license terms on your changes. In return you must meet four conditions, which the license labels (a) to (d).

What you must include

(a) A copy of the Apache License 2.0. Everyone who receives the library or your modified version must get one.

(b) A change notice in every file you modified. The notice must be prominent and must say that you changed the file.

(c) The original notices, in the source code. If you distribute the source code of your modified version, it must keep every copyright, patent, trademark and attribution notice that the original source code carries. You may leave out only the notices that do not relate to any part of your modified version.

(d) The attributions from the NOTICE file. This applies only if the library is distributed with a text file named NOTICE. In that case your modified version must include a readable copy of the attribution notices in that file. Here too you may leave out the notices that do not relate to any part of your modified version. Put the copy in at least one of these places.

    - A NOTICE text file distributed with your modified version.
    - The source code or the documentation, if you provide them along with your modified version.
    - A display that your modified version generates, if and wherever third-party notices like these normally appear.

You may add your own attribution notices next to the original NOTICE text or as an addendum to it. They must not read as if they changed the license. The NOTICE file is for information only and does not change the license.

Your own terms on your changes

Yes, you may use your own terms. You may add your own copyright statement to your modifications. You may also offer additional or different license terms for use, reproduction or distribution, either for your modifications alone or for your modified version as a whole.

There is one limit. Your use, reproduction and distribution of the original library must still comply with the conditions of the Apache License, including the four above. Your own terms do not replace them.

```

## Case `en_technical`

**Reader.** a developer who uses git every day (commit, branch, merge, stash) but has never used git worktree, and wants to fix an urgent bug on another branch without stashing or committing unfinished work.

### Source material (original text)

```text

DESCRIPTION
-----------

Manage multiple working trees attached to the same repository.

A git repository can support multiple working trees, allowing you to check
out more than one branch at a time.  With `git worktree add` a new working
tree is associated with the repository, along with additional metadata
that differentiates that working tree from others in the same repository.
The working tree, along with this metadata, is called a "worktree".

This new worktree is called a "linked worktree" as opposed to the "main
worktree" prepared by linkgit:git-init[1] or linkgit:git-clone[1].
A repository has one main worktree (if it's not a bare repository) and
zero or more linked worktrees. When you are done with a linked worktree,
remove it with `git worktree remove`.

In its simplest form, `git worktree add <path>` automatically creates a
new branch whose name is the final component of _<path>_, which is
convenient if you plan to work on a new topic. For instance, `git
worktree add ../hotfix` creates new branch `hotfix` and checks it out at
path `../hotfix`. To instead work on an existing branch in a new worktree,
use `git worktree add <path> <branch>`. On the other hand, if you just
plan to make some experimental changes or do testing without disturbing
existing development, it is often convenient to create a 'throwaway'
worktree not associated with any branch. For instance,
`git worktree add -d <path>` creates a new worktree with a detached `HEAD`
at the same commit as the current branch.

If a working tree is deleted without using `git worktree remove`, then
its associated administrative files, which reside in the repository
(see "DETAILS" below), will eventually be removed automatically (see
`gc.worktreePruneExpire` in linkgit:git-config[1]), or you can run
`git worktree prune` in the main or any linked worktree to clean up any
stale administrative files.

If the working tree for a linked worktree is stored on a portable device
or network share which is not always mounted, you can prevent its
administrative files from being pruned by issuing the `git worktree lock`
command, optionally specifying `--reason` to explain why the worktree is
locked.

```

### Version A

```text

Fixing an urgent bug on another branch with git worktree

A git repository can have more than one working tree, so you can have two branches checked out at the same time, each in its own directory. You leave your unfinished work exactly as it is, with nothing committed or stashed, and fix the bug in a second directory.

The steps

1. From inside your repository, create a second working tree for the branch that needs the fix.

       git worktree add ../hotfix release-1.2

   The first argument is the path of the new directory. The second is an existing branch, which git checks out there. `../hotfix` and `release-1.2` are examples.

2. Go to the new directory, fix the bug and commit as usual.

       cd ../hotfix

   Both directories are attached to the same repository, so the commit is on that branch as soon as you make it.

3. When you are done, go back to your original directory and remove the second working tree.

       git worktree remove ../hotfix

Two other ways to create one

- `git worktree add ../hotfix`, with only a path, creates a new branch named after the last part of the path, here `hotfix`, and checks it out in that directory. This is convenient for starting new work. The new branch starts at the commit you have checked out now, not at the branch that has the bug.

- `git worktree add -d <path>` creates a throwaway working tree that is not tied to any branch. It has a detached `HEAD` at the same commit as your current branch. Use it for experiments or tests that should not disturb your ongoing work.

Terms you will see

The directory you got from `git init` or `git clone` is the main worktree. Each one you add is a linked worktree. "Worktree" means the working tree plus the metadata git keeps to tell it apart from the others in the same repository. A repository has one main worktree and any number of linked ones.

If you delete the directory by hand

A linked worktree has administrative files inside the repository. If you delete its directory without `git worktree remove`, those files stay behind. Git removes them automatically after a while (see `gc.worktreePruneExpire` in the git-config documentation). To clean them up right away, run `git worktree prune` in the main worktree or in any linked one.

If a linked worktree lives on a portable drive or a network share that is not always mounted, run `git worktree lock <path>` so that its administrative files are not pruned while it is unavailable. You can add `--reason` to record why it is locked.

```

### Version B

```text

Fixing an urgent bug on another branch with git worktree

You do not need to stash or commit your unfinished work. `git worktree add <path> <branch>` checks out the other branch in a second folder, so you have both branches checked out at the same time. Your current folder stays exactly as it is, uncommitted changes included, while you fix the bug in the new one.


The steps

Suppose the bug is on an existing branch called `release`. Start in the folder where you are working now.

1. Create a second folder with `release` checked out in it.

       git worktree add ../hotfix release

   `../hotfix` is the path of the new folder. In this example it sits beside your current one.

2. Move to the new folder, fix the bug, then commit and push as you always do.

       cd ../hotfix
       # edit and test here, then
       git commit -am "Fix crash on startup"

   The new folder is a fresh checkout and holds only tracked files. Files that git ignores in your original folder, such as installed dependencies or a local configuration file, are not there. You may have to install or build before you can test.

3. Go back to your original folder and remove the second one.

       git worktree remove ../hotfix

   This deletes the folder. The branch and the commits you made stay in the repository. If the folder still holds uncommitted changes or untracked files, git refuses to remove it, so commit or discard them first.


What git did

The folder that holds your checked-out files is a working tree. A git repository can support multiple working trees, and that is what allows you to check out more than one branch at a time. `git worktree` is the command that manages multiple working trees attached to the same repository.

With `git worktree add`, git associates a new working tree with the repository. It also records additional metadata that differentiates that working tree from the others in the same repository. A working tree together with this metadata is called a worktree.

The worktree you created in step 1 is a linked worktree. The one you had from the start, prepared by `git init` or `git clone`, is the main worktree. A repository has one main worktree, unless it is a bare repository (one with no checked-out files), and zero or more linked worktrees. When you are done with a linked worktree, you remove it with `git worktree remove`, as in step 3.

Both worktrees are attached to the same repository. That is why the commit you made in `../hotfix` is on `release` at once, and why you can see it from your original folder without pushing or pulling anything.


Two other ways to create a worktree

To start a new branch, leave out the branch argument. In its simplest form, `git worktree add <path>` automatically creates a new branch whose name is the final component of `<path>`. This is convenient if you plan to work on a new topic. For instance, `git worktree add ../hotfix` creates a new branch `hotfix` and checks it out at path `../hotfix`. Mind this when the bug is on a branch that already exists. With `git worktree add ../hotfix` alone you would not be on `release`. You would be on a new branch `hotfix` that starts at the commit you have checked out now.

To try something without a branch, use `-d`. If you only plan to make some experimental changes or do testing without disturbing existing development, it is often convenient to create a throwaway worktree that is not associated with any branch. For instance, `git worktree add -d <path>` creates a new worktree with a detached `HEAD` at the same commit as the current branch.


If a worktree folder goes missing

Git keeps administrative files for each linked worktree inside the repository. They are the metadata mentioned above, and the DETAILS section of the git-worktree manual page describes them.

If a working tree is deleted without using `git worktree remove`, for example because you deleted the folder by hand, its administrative files stay in the repository. Git will eventually remove them automatically. The setting `gc.worktreePruneExpire`, described in the git-config documentation, governs when. You can also run `git worktree prune` in the main worktree or in any linked worktree to clean up any stale administrative files yourself.

A linked worktree can have its working tree on a portable device or a network share that is not always mounted. While the device is away, git cannot find the folder and could prune its administrative files. You can prevent that with the `git worktree lock` command. Its optional `--reason` lets you explain why the worktree is locked.

```

## Case `en_admin`

**Reader.** the owner of a small limited liability company in Ohio, whose two owners are both U.S. citizens, who has heard about beneficial ownership reports to FinCEN and needs to know what the company and its owners no longer have to report. Not a lawyer.

### Source material (original text)

```text

Beneficial Ownership Information Reporting Requirement Revision

SUMMARY: FinCEN is issuing this final rule to adopt as final and with certain limited changes the interim final rule issued on March 26, 2025, which narrowed beneficial ownership information (BOI) reporting requirements under FinCEN's regulations implementing the Corporate Transparency Act (CTA). In particular, this final rule not only continues to exempt reporting companies from having to report the BOI of U.S. person beneficial owners and U.S. person beneficial owners from having to provide BOI to reporting companies; it also exempts reporting companies from having to submit information about their U.S. person company applicants to FinCEN and exempts U.S. person company applicants from any obligation to provide their information. In addition, the final rule exempts all U.S. persons from the requirement to update information already provided to FinCEN in connection with obtaining a FinCEN identifier (FinCEN ID).

```

### Version A

```text

What your LLC and its owners no longer have to report to FinCEN

FinCEN has issued a final rule that narrows the beneficial ownership reporting required under the Corporate Transparency Act. Beneficial ownership information, or BOI, is the identifying information about the people who own or control a company. The rule's exemptions cover "U.S. persons", a term that includes U.S. citizens, so they cover both owners of your company.

What the company no longer has to report

- The BOI of its two owners.
- Information about its company applicant, if that person is a U.S. person. The company applicant is the person who filed the paperwork that created the company.

What the owners no longer have to do

- Give their BOI to the company.
- Provide their information as company applicant, if one of you filed the paperwork that created the company.
- Update the information given to FinCEN to obtain a FinCEN identifier (FinCEN ID), if either of you has one.

What changed with the final rule

The exemption for the owners' BOI has been in place since an interim rule issued on March 26, 2025. The final rule keeps it and adds the exemptions for company applicants and for FinCEN ID updates.

What this summary does not tell you

All of this comes from the official summary of the rule, not from its full text. The summary does not say when the final rule takes effect, and it does not say whether a company like yours has anything else left to file. Both answers are in the full rule, Federal Register document 2026-16576, "Beneficial Ownership Information Reporting Requirement Revision".

```

### Version B

```text

What your LLC and its two owners no longer have to report to FinCEN

Your company does not have to report beneficial ownership information about you or your co-owner to FinCEN, and neither of you has to give that information to the company. The reason is that you are both U.S. citizens, and FinCEN's rule exempts companies from reporting this information about owners who are U.S. persons. Whether the LLC still has to file a report of any kind is a separate question. The rule's summary, which is all this text draws on, does not answer it, and the last section says where to check.

Beneficial ownership information (BOI) is identifying information about a company's beneficial owners, who are broadly the people who own or control it. FinCEN, the Financial Crimes Enforcement Network, is the U.S. Treasury bureau that receives it.


What is no longer required

FinCEN is issuing a final rule titled "Beneficial Ownership Information Reporting Requirement Revision" (Federal Register document 2026-16576). It adopts as final, with certain limited changes, an interim final rule issued on March 26, 2025. That interim rule narrowed the BOI reporting requirements under FinCEN's regulations implementing the Corporate Transparency Act (CTA).

The summary of the final rule singles out five exemptions, and each one is for U.S. persons. The summary does not define "U.S. person". Under the definition that FinCEN's regulations use, a U.S. citizen is a U.S. person, so the two of you qualify.

The final rule continues two exemptions from the interim rule.

1. A reporting company does not have to report the BOI of its beneficial owners who are U.S. persons. "Reporting company" is the rule's name for a company that has to file BOI reports. For your LLC, this means it reports no BOI about either of you.
2. Beneficial owners who are U.S. persons do not have to provide BOI to the reporting company. Neither of you has to hand your information to the LLC for a report.

The final rule also contains three more.

3. A reporting company does not have to submit information to FinCEN about its company applicants who are U.S. persons. A company applicant is, broadly, the person who filed the document that created the company, or who directed that filing. For an Ohio LLC that document is the articles of organization filed with the Ohio Secretary of State. If one of you filed it, this covers you.
4. Company applicants who are U.S. persons have no obligation to provide their information.
5. No U.S. person has to update information already provided to FinCEN in connection with obtaining a FinCEN identifier (FinCEN ID). If either of you gave FinCEN your information to get a FinCEN ID, you no longer have to update that information when it changes.


What the summary does not tell you

- The date on which the final rule takes effect.
- Which companies are reporting companies. So the summary does not say whether an LLC formed in Ohio still has to file any report at all. To find out, check FinCEN's beneficial ownership page at fincen.gov/boi.

```

## Case `en_email`

**Reader.** the 60 staff of a company that is moving to a new office next month. Most come to work by bus, by bike or by car.

### Source material (notes)

```text

Notes for an email to all staff about the office move
- we move from 14 Harbour Street to Unit 3, Riverside Park. last day at Harbour Street is Thursday 11 December. Riverside Park opens Monday 15 December. Friday 12 December everyone works from home
- crates arrive on each floor Monday 8 December, 3 per person. label each crate with your name and your new desk number (seating plan attached)
- desks packed by Wednesday 10 December, 5pm
- IT moves desktop computers Thursday evening. laptops go home with you on Thursday
- personal items are not covered by the movers' insurance. take anything valuable home
- parking at Riverside: 20 spaces for 60 staff. request by form, closes Friday 28 November. priority to blue badge holders and staff with caring responsibilities, then a draw for the rest
- bike storage: 30 covered spaces plus showers (Harbour Street has none)
- buses 7 and 12 stop 200 m from the entrance. from January the company pays half of a monthly bus pass (£72 a month), through payroll. apply on the HR form by 31 December
- no canteen nearby. bigger kitchen in the new office, and a cafe at the park entrance open 8 to 3
- questions to the facilities team, extension 240
- from Priya Shah, Office Manager

```

### Version A

```text

Subject: Office move to Riverside Park. Key dates and what you need to do

Hello everyone,

We are moving from 14 Harbour Street to Unit 3, Riverside Park. The new office opens on Monday 15 December. Here is what happens and what you need to do, in date order.

- By Friday 28 November. If you want a parking space at the new office, ask for one on the parking request form. See "By car" below.
- Monday 8 December. Crates arrive on each floor. There are 3 for each person.
- By 5pm on Wednesday 10 December. Pack your desk. Label each crate with your name and your new desk number, which is on the seating plan attached to this email. Take anything valuable home instead of packing it, because the movers' insurance does not cover personal items.
- Thursday 11 December. This is our last day at Harbour Street. Take your laptop home with you. IT will move desktop computers that evening, so you do not need to pack yours.
- Friday 12 December. Everyone works from home.
- Monday 15 December. We start work at Unit 3, Riverside Park.
- By 31 December. If you want the company to pay half of your bus pass, apply on the HR form. See "By bus" below.

Getting to Riverside Park

By car. There are 20 parking spaces for our 60 staff, so we cannot give everyone a space. To ask for one, fill in the parking request form. It closes on Friday 28 November. Blue badge holders and staff with caring responsibilities get priority. A draw decides the remaining spaces.

By bus. Buses 7 and 12 stop 200 m from the entrance. From January the company pays half the cost of a monthly bus pass, through payroll. A pass costs £72 a month, so the company pays £36 and you pay £36. To get this, apply on the HR form by 31 December.

By bike. There are 30 covered bike spaces, plus showers (Harbour Street has none).

Food

There is no canteen near the new office. It has a bigger kitchen, and there is a cafe at the park entrance, open from 8am to 3pm.

Questions

Call the facilities team on extension 240.

Priya Shah
Office Manager

```

### Version B

```text

Subject: Office move to Riverside Park. What to do and by when

Dear all,

We are moving from 14 Harbour Street to Unit 3, Riverside Park. Our last day at Harbour Street is Thursday 11 December. On Friday 12 December everyone works from home, and Riverside Park opens on Monday 15 December.

This email tells you what to do before the move and how to get to the new office. The seating plan is attached.

KEY DATES

- Friday 28 November. Last day to request a parking space.
- Monday 8 December. Crates arrive on each floor.
- Wednesday 10 December, 5pm. Your desk must be packed.
- Thursday 11 December. Last day at Harbour Street. Take your laptop home.
- Friday 12 December. Everyone works from home.
- Monday 15 December. First day at Riverside Park.
- Wednesday 31 December. Last day to apply for the bus pass scheme.

PACKING YOUR DESK

You will get three crates. Label each one with your name and your new desk number, which you will find on the attached seating plan. Everything must be packed by 5pm on Wednesday 10 December.

Personal items are not covered by the movers' insurance, so please take anything valuable home.

IT will move the desktop computers on Thursday evening. If you have a laptop, take it home with you on Thursday. You will need it to work from home on Friday.

GETTING TO RIVERSIDE PARK

By bus. Buses 7 and 12 stop 200 m from the entrance. From January the company will pay half the cost of a monthly bus pass through payroll. A pass costs £72 a month, so your share would be £36. To join, apply on the HR form by 31 December.

By bike. There are 30 covered bike spaces, and showers, which we do not have at Harbour Street.

By car. There are 20 parking spaces for 60 staff, so we cannot give one to everyone. Blue badge holders and staff with caring responsibilities have priority, and the remaining spaces will be allocated by a draw. If you want a space, fill in the parking request form by Friday 28 November.

FOOD

There is no canteen near Riverside Park. The new office has a bigger kitchen, and there is a cafe at the park entrance, open from 8am to 3pm.

QUESTIONS

Please contact the facilities team on extension 240.

Priya Shah
Office Manager

```

## Case `en_report`

**Reader.** the trustees of a small charity that runs a youth music programme, who must decide whether to renew the contract with their online donation platform. Not finance specialists.

### Source material (notes)

```text

Notes for a report to the trustees on the online donation platform
- current platform GiveEasy. fee 4.5% plus 20p per donation. contract renews on 1 February. to leave we must give notice by 31 December
- last 12 months: 1,840 donations, £61,200 in total
- alternative A, DonateHub. 2.9% plus 30p per donation, plus £25 a month. claims Gift Aid automatically, like GiveEasy
- alternative B, our bank's payment page. 1.4% plus 20p, no monthly fee. no automatic Gift Aid (our volunteer treasurer estimates about 2 hours a month to claim it by hand). no recurring donations yet, the bank says it is planned for next year
- 38% of the money comes from about 210 monthly donors, who give about £9 a month on average
- if we switch, monthly donors have to sign up again on the new platform. DonateHub can move them with their consent, and says 70 to 80% usually move over
- GiveEasy told us they might offer 3.5% to charities that raise under £100k a year if we ask before renewal
- our fundraising volunteer recommends staying with GiveEasy one more year and asking for the lower fee

```

### Version A

```text

ONLINE DONATION PLATFORM. RENEW OR SWITCH

Report to the trustees


THE DECISION

Our contract with GiveEasy, the platform that takes our online donations, renews on 1 February. If we want to leave, we must give notice by 31 December. The trustees need to decide before that date whether to stay or to move to another platform.


RECOMMENDATION

Stay with GiveEasy for one more year, and ask it now for a lower fee.

This is the recommendation of our fundraising volunteer, and the figures in this report support it. The two alternatives would save between about £500 and £1,900 a year in fees. Each of them would put at risk a larger sum from the £23,000 a year that our monthly donors give.


WHAT WE PAY NOW

GiveEasy keeps 4.5% of every donation, plus 20p. In the last 12 months we received 1,840 donations worth £61,200 in total. On those figures GiveEasy kept about £3,122, which is roughly 5p of every pound donated.

GiveEasy has told us it might lower the 4.5% to 3.5% for charities that raise under £100,000 a year, if we ask before the renewal. We are well under that limit. The lower rate would bring our fees down to about £2,510 a year, a saving of £612. This is not yet a firm offer.


THE TWO ALTERNATIVES

DonateHub keeps 2.9% of every donation plus 30p, and charges £25 a month on top. Like GiveEasy, it claims Gift Aid for us automatically. Gift Aid is the tax relief we reclaim on donations from UK taxpayers.

Our bank's payment page keeps 1.4% of every donation plus 20p, with no monthly charge. It is the cheapest option, but it lacks two things we have today. It does not claim Gift Aid automatically, and our volunteer treasurer estimates that claiming it by hand would take about 2 hours a month. It also cannot take recurring donations. The bank says this is planned for next year.


WHAT EACH OPTION WOULD COST IN A YEAR

These figures apply each platform's fees to the donations of the last 12 months.

Option                        Fees                        Cost a year   Saving on today
GiveEasy, current fee         4.5% + 20p                  £3,122        none
GiveEasy, lower fee           3.5% + 20p                  £2,510        £612
DonateHub                     2.9% + 30p + £25 a month    £2,627        £495
Bank payment page             1.4% + 20p                  £1,225        £1,897

If GiveEasy grants the lower fee, it becomes cheaper than DonateHub by about £117 a year.


WHY THE MONTHLY DONORS DECIDE THE QUESTION

About 210 people give to us every month, about £9 each on average. Together they provide 38% of our online income, or about £23,000 a year. If we change platform, every one of them has to sign up again on the new one. Some will not.

With DonateHub, monthly donors can be moved across if they consent. DonateHub says that 70 to 80% usually move. If that holds for us, we would lose 20 to 30% of our monthly donors, which is about 40 to 65 people and about £4,700 to £7,000 a year. That loss is between nine and fourteen times the £495 we would save in fees. The 70 to 80% figure is DonateHub's own, and we have not checked it independently.

With the bank, monthly giving is not possible at all today. Moving now would save about £1,900 a year in fees and would leave our monthly donors with no way to keep giving each month through the platform. The £23,000 they give would be at risk until the bank adds recurring donations, and the bank has given no date beyond "next year".

Staying with GiveEasy is the only option that leaves the monthly donors undisturbed.


WHAT WE DO NOT KNOW

Whether GiveEasy will grant the lower fee. It said it "might". If it refuses, staying still costs only £495 a year more than DonateHub, and avoids the loss of monthly donors described above. The recommendation does not depend on GiveEasy's answer.

The exact number of donations. Our records show 1,840 donations in the year, but 210 monthly donors would make about 2,520 payments on their own. One of the two figures needs checking. It does not change the order of the options in the table. Each extra donation adds 20p to the cost of GiveEasy and the bank, and 30p to the cost of DonateHub, so a higher count makes DonateHub slightly less attractive.

When the bank will offer recurring donations. Once it does, its low fees would make it worth a fresh look.


WHAT WE ASK THE TRUSTEES TO AGREE

1. Ask GiveEasy in writing now for the 3.5% rate, so that we have its answer before the notice deadline of 31 December.
2. Let the GiveEasy contract renew on 1 February for one more year.
3. Review the question again before next year's notice deadline, and look again at the bank's payment page if it can take monthly donations by then.

```

### Version B

```text

Should we renew our contract with GiveEasy?

Report to the trustees on our online donation platform

The decision

GiveEasy is the platform that takes our online donations. Our contract with it renews on 1 February, and to leave we must give notice by 31 December. You need to decide by then whether we stay or switch.

Our fundraising volunteer recommends that we stay with GiveEasy for one more year and ask it for a lower fee. The figures in this report support that. The two alternatives, DonateHub and our bank's payment page, charge lower fees. But both put our monthly donations at risk, and monthly donors give 38% of the money we raise online.

What we raise and what GiveEasy costs

In the last 12 months we received 1,840 donations, £61,200 in total. GiveEasy keeps 4.5% of each donation plus 20p. On a £10 donation that is 65p. On last year's donations it adds up to £3,122, about 5p in every pound.

About 210 people give every month, about £9 each on average. Together they give 38% of the money, which is about £23,300 a year. If we switch platform, these donors have to sign up again on the new one.

A note on the figures. Every yearly cost in this report applies the platform's fees to last year's 1,840 donations and £61,200, and is rounded to the nearest pound. The count of 1,840 needs checking, because 210 monthly donors alone would make about 2,520 donations a year. A higher count would raise every cost below. It would not change which option is cheapest or the order of the others.

The three options

1. Stay with GiveEasy

- At today's fee of 4.5% plus 20p per donation, a year costs £3,122.
- GiveEasy has told us it might offer 3.5% to charities that raise under £100,000 a year, if we ask before renewal. Our online donations of £61,200 are under that figure. If the 20p per donation stays, a year would then cost £2,510, which is £612 less than today.
- Nothing changes for donors. GiveEasy claims Gift Aid for us automatically. Gift Aid is the tax a charity can claim back on donations from UK taxpayers.

2. Move to DonateHub

- DonateHub charges 2.9% plus 30p per donation, plus £25 a month. A year would cost £2,627. That is £495 less than GiveEasy today and £117 more than GiveEasy at 3.5%.
- It claims Gift Aid automatically, like GiveEasy.
- DonateHub can move our monthly donors across with their consent. It says 70 to 80% usually move. If 20 to 30% did not, we would lose between 42 and 63 monthly donors and between £4,700 and £7,000 a year in donations. Even the lower figure is more than nine times the £495 saved in fees.

3. Move to our bank's payment page

- The bank charges 1.4% plus 20p per donation, with no monthly fee. A year would cost £1,225, which is £1,897 less than GiveEasy today.
- It does not offer recurring donations yet, so nobody could set up a monthly gift there. The bank says this is planned for next year. Our monthly donors give about £23,300 a year, which is about twelve times the saving in fees.
- It does not claim Gift Aid automatically. Our volunteer treasurer estimates that claiming it by hand would take about 2 hours a month, which is 24 hours a year.

Why the recommendation holds

Staying is the safer choice whether or not GiveEasy agrees to the lower fee.

- If GiveEasy agrees to 3.5%, it costs £117 a year less than DonateHub, and no monthly donor has to sign up again.
- If GiveEasy refuses, staying costs £495 a year more than DonateHub. That is far less than the donations we could lose by moving.
- The bank's page is the cheapest by far, but it cannot serve our monthly donors until it offers recurring donations. It is worth comparing again before next year's renewal.

Next step if you agree

We ask GiveEasy for the 3.5% fee now. GiveEasy wants the request before the renewal on 1 February, but after 31 December we can no longer leave if the answer is no.

```

## Case `en_instructions`

**Reader.** new volunteers at a food bank who are about to do their first Saturday sorting shift.

### Source material (notes)

```text

Notes for instructions for new Saturday volunteers at the food bank
- shift is 9:00 to 12:30. arrive at 8:45 to sign in at the front desk (red book) and pick up a hi-vis vest
- closed shoes only. anyone in open-toed shoes is sent home, because of the pallets
- under 16s only with a parent or guardian on the same shift. 16 and 17 year olds need a consent form signed by a parent
- first 15 minutes, safety briefing with the shift lead (name on the whiteboard)
- the job is sorting donated food into crates by category: tins, dry goods, breakfast, toiletries, baby
- check dates. "use by" passed: always reject. "best before" passed: tins and dry goods are fine up to 3 months after, baby food never
- dented tins are fine unless the dent is on the seam, or the tin is bulging or leaking. then reject
- rejected items go in the grey bin, not the general waste
- do not lift more than 15 kg on your own. a full crate of tins is about 18 kg, so ask someone
- break 10:45 to 11:00, tea and coffee in the back room
- if you cannot come, text Sam, the volunteer coordinator, on 07700 900 123 by 6pm on Friday
- no parking on site. use the supermarket car park next door, free for 3 hours

```

### Version A

```text

YOUR FIRST SATURDAY SORTING SHIFT

The shift runs from 9:00 to 12:30. Please arrive at 8:45.


BEFORE YOU COME

Wear closed shoes. We move food on pallets, and anyone in open-toed shoes is sent home.

Check the age rules.
- Under 16s can only volunteer with a parent or guardian on the same shift.
- If you are 16 or 17, bring a consent form signed by a parent.

Plan where to park. There is no parking on site. Use the supermarket car park next door, which is free for 3 hours. You will be with us for about 3 hours 45 minutes, so check the car park signs for what applies after the free period.

If you cannot come, text Sam, the volunteer coordinator, on 07700 900 123 by 6pm on Friday.


WHEN YOU ARRIVE, AT 8:45

1. Sign in at the front desk, in the red book.
2. Pick up a hi-vis vest.
3. Look at the whiteboard for the name of your shift lead.

The first 15 minutes of the shift are a safety briefing with the shift lead.


THE JOB

You will sort donated food into crates, one crate for each category.

- Tins
- Dry goods
- Breakfast
- Toiletries
- Baby

Check every item before you put it in a crate.

1. Check the date.

- "Use by" date has passed. Always reject.
- "Best before" date has passed, on tins and dry goods. Accept up to 3 months after the date. A tin dated two months ago goes in the crate. A tin dated four months ago is rejected.
- "Best before" date has passed, on baby food. Always reject.

2. Check the tin.

A dented tin is fine. Reject a tin only if
- the dent is on the seam, which is the join along the side or around the rim,
- the tin is bulging, or
- the tin is leaking.

3. Put rejected items in the grey bin. Do not put them in the general waste.

If you are not sure about an item, ask your shift lead.


LIFTING

Do not lift more than 15 kg on your own. A full crate of tins weighs about 18 kg, so always ask someone to help you with one.


BREAK

The break is from 10:45 to 11:00. Tea and coffee are in the back room.

```

### Version B

```text

Your first Saturday sorting shift

Your shift runs from 9:00 to 12:30. Arrive at 8:45 to sign in. Wear closed shoes to protect your feet around the pallets. Anyone in open-toed shoes is sent home.

Before the day

- If you are under 16, you can only come with a parent or guardian who is on the same shift.
- If you are 16 or 17, you need a consent form signed by a parent.
- There is no parking on site. Use the supermarket car park next door, which is free for 3 hours. From 8:45 to 12:30 is 3 hours 45 minutes, so check the car park signs for what applies after 3 hours.
- If you cannot come, text Sam, the volunteer coordinator, on 07700 900 123 by 6pm on Friday.

On the day

- 8:45. Sign in at the front desk, in the red book, and pick up a hi-vis vest.
- 9:00. Safety briefing with the shift lead, for 15 minutes. The shift lead's name is on the whiteboard.
- 9:15. Sorting starts.
- 10:45 to 11:00. Break. There is tea and coffee in the back room.
- 12:30. The shift ends.

How to sort

You sort donated food into crates by category. The five categories are tins, dry goods, breakfast, toiletries and baby items.

Before an item goes in a crate, check its date. If it is a tin, check the tin too.

1. Check the date

A "use by" date is about safety. A "best before" date is about quality, so some food is still fine after it.

- The "use by" date has passed. Always reject the item.
- The "best before" date has passed on baby food. Always reject it.
- The "best before" date has passed on a tin or on dry goods. Keep the item if the date passed 3 months ago or less. Reject it if the date passed more than 3 months ago. For example, a tin marked best before 1 March is fine until 1 June.

2. Check the tin

The seams of a tin are the joins around its top and bottom and down its side.

- A dent is fine if it is away from the seams.
- Reject the tin if the dent is on a seam, or if the tin is bulging or leaking.

3. Put rejected items in the grey bin

Do not put them in the general waste.

These rules do not cover every case, for example breakfast items or toiletries past their "best before" date. If you are not sure about an item, ask the shift lead.

Lifting crates

Do not lift more than 15 kg on your own. A full crate of tins weighs about 18 kg, so ask someone to help you lift it.

```
