# Lectura a ciegas del piloto 3

Son cuatro casos. En cada uno hay un lector, un material de partida (unas notas o un texto original) y dos versiones, A y B. Una la escribió un agente con la skill y la otra el mismo modelo sin ella. El archivo no dice cuál es cuál, y el orden cambia de un caso a otro.

## Cómo leer cada caso

1. Leé primero quién es el lector y qué quiere. Leé las dos versiones como si fueras esa persona.
2. Después mirá el material de partida, para ver si alguna versión dice algo que el material no dice o calla algo que ese lector necesita.

## Qué valorar, en este orden

1. Si le contesta lo que vino a buscar y le alcanza para actuar.
2. Si es correcta. Un dato cambiado o inventado pesa más que cualquier problema de estilo.
3. Si se entiende en una sola lectura, sin volver atrás.
4. Si le sobra algo. Un texto no es mejor por ser más corto ni por ser más completo.
5. Cómo suena. Lo que a vos te molestaría leer cuenta.

## Qué anotar

Para cada caso, A, B o empate, y el motivo en una línea. Si ves un error, anotalo con la versión en que está. Las respuestas se decodifican con `clave_gabriel.json`.

## Caso `es_correo`

**Lector.** Jorge Pereira, propietario del apartamento 302 de un edificio de Montevideo. Vive en otra ciudad y alquila el apartamento. Tiene que elegir cómo paga su parte de la obra y avisarle a su inquilino.

### Material de partida (notas)

```text

Notas para un correo a un propietario (Jorge Pereira, apartamento 302)
- la asamblea del 4 de noviembre aprobó por mayoría cambiar la bomba de agua del edificio. la actual tiene 18 años y se rompió 3 veces este año
- costo total $ 186.000 con instalación, empresa Hidrotec. se reparte por coeficiente. el 302 tiene coeficiente 4,5 %
- se puede pagar en una cuota con los gastos comunes de diciembre o en 3 cuotas iguales en diciembre, enero y febrero, sin recargo
- tiene que avisar cómo paga antes del 25 de noviembre. si no avisa, va en una cuota en diciembre
- la obra es el martes 2 de diciembre de 9 a 15. ese horario no hay agua en todo el edificio
- el 302 está alquilado y la administración no tiene el contacto del inquilino. hay que pedirle a Jorge que le avise. sugerencia para el inquilino, juntar agua el día antes
- el presupuesto está en la web de la administración, con la clave del edificio
- Administración Rivera, 2908 4455, de lunes a viernes de 10 a 17
- firma Lucía Rivera, administradora

```

### Versión A

```text

Asunto: Bomba de agua nueva. Le corresponden $ 8.370 y el martes 2 de diciembre no hay agua

Estimado Jorge:

La asamblea del 4 de noviembre aprobó por mayoría cambiar la bomba de agua del edificio, que tiene 18 años y se rompió 3 veces este año. Al apartamento 302 le corresponde pagar $ 8.370. Le pedimos dos cosas.

1. Que nos diga, antes del 25 de noviembre, cómo va a pagar.
2. Que le avise a su inquilino que el martes 2 de diciembre, de 9 a 15 horas, no va a haber agua.

Puede pagar de dos formas.

- En una cuota de $ 8.370, con los gastos comunes de diciembre.
- En 3 cuotas iguales de $ 2.790, en diciembre, enero y febrero, sin recargo.

Para decirnos cuál elige, llame al 2908 4455, de lunes a viernes de 10 a 17 horas. Si no nos avisa antes del 25 de noviembre, le cobraremos los $ 8.370 en una cuota, con los gastos comunes de diciembre.

El corte de agua es para instalar la bomba y alcanza a todo el edificio. No tenemos el contacto de su inquilino, y por eso le pedimos que le avise usted. Puede sugerirle que junte agua el día anterior.

La bomba nueva, de la empresa Hidrotec, cuesta $ 186.000 con la instalación. Ese costo se reparte según el coeficiente de cada apartamento. El del 302 es de 4,5 %, y de ahí salen los $ 8.370. El presupuesto está en la web de la administración. Para verlo necesita la clave del edificio.

Saludos cordiales,

Lucía Rivera
Administradora
Administración Rivera

```

### Versión B

```text

Asunto: Cambio de la bomba de agua. Su parte del costo y corte de agua del 2 de diciembre

Estimado Jorge:

La asamblea del 4 de noviembre aprobó por mayoría cambiar la bomba de agua del edificio. Le escribo porque necesito dos cosas de usted. La primera es que me diga antes del 25 de noviembre cómo quiere pagar su parte. La segunda es que le avise a su inquilino que el martes 2 de diciembre el edificio va a estar sin agua de 9 a 15.

SU PARTE DEL COSTO

La obra cuesta $ 186.000 con la instalación incluida y la hace la empresa Hidrotec. El costo se reparte por coeficiente. Al apartamento 302 le corresponde el 4,5 %, que son $ 8.370.

Puede pagar de dos maneras, las dos sin recargo.

1. En una cuota de $ 8.370, con los gastos comunes de diciembre.
2. En tres cuotas de $ 2.790, con los gastos comunes de diciembre, enero y febrero.

Para elegir alcanza con que responda este correo o llame al 2908 4455, de lunes a viernes de 10 a 17. Si no tengo su respuesta antes del 25 de noviembre, el importe completo se carga en una cuota en diciembre.

EL CORTE DE AGUA

La obra se hace el martes 2 de diciembre, de 9 a 15. Durante esas horas no va a haber agua en todo el edificio.

La administración no tiene el contacto de su inquilino, así que le pido que le avise usted. Le conviene juntar agua el día anterior.

POR QUÉ SE CAMBIA LA BOMBA

La bomba actual tiene 18 años y se rompió tres veces este año. Si quiere ver el presupuesto, está en la web de la administración y se entra con la clave del edificio.

Saludos,

Lucía Rivera
Administradora
Administración Rivera
2908 4455, de lunes a viernes de 10 a 17

```

## Caso `es_instrucciones`

**Lector.** los pacientes de una policlínica de barrio, de todas las edades, que se van a hacer un análisis de sangre.

### Material de partida (notas)

```text

Notas para las instrucciones del análisis de sangre (policlínica)
- análisis de sangre de lunes a viernes de 7 a 9:30, por orden de llegada, en el primer piso. los sábados no
- traer la orden del médico y la cédula. sin orden no se hace
- ayuno de 8 horas antes de la extracción. solo se puede tomar agua. nada de café, mate ni chicle
- si la orden pide triglicéridos, el ayuno es de 12 horas
- los medicamentos de todos los días se toman igual, con agua, salvo que el médico haya dicho otra cosa. quien usa insulina consulta antes con su médico qué hacer esa mañana
- quien toma anticoagulantes le avisa al enfermero antes de la extracción
- no hacer ejercicio fuerte el día antes
- niños menores de 12 años solo los lunes y jueves, con un adulto
- resultados a los 3 días hábiles en la web, con la cédula y la contraseña que se entrega en el mostrador. el de glucosa sola está el mismo día desde las 14

```

### Versión A

```text

Análisis de sangre. Qué traer y cómo prepararse


Cuándo y dónde

Los análisis de sangre se hacen de lunes a viernes, de 7 a 9:30 de la mañana, en el primer piso. Se atiende por orden de llegada. Los sábados no hay análisis.

A los niños menores de 12 años se los atiende solo los lunes y los jueves. Tienen que venir con un adulto.


Qué traer

- La orden del médico. Sin la orden no se hace el análisis.
- La cédula.


Cómo prepararse

El día anterior no haga ejercicio fuerte.

Venga en ayuno. Quiere decir pasar sin comer las 8 horas anteriores a que le saquen sangre. En esas horas puede tomar agua y nada más. No tome café ni mate, y no masque chicle.

Si su orden pide triglicéridos, el ayuno es de 12 horas.

Se atiende desde las 7 de la mañana. Para llegar con el ayuno cumplido, termine de comer a esta hora.

Su orden                   Ayuno       Termine de comer
No pide triglicéridos      8 horas     antes de las 11 de la noche
Pide triglicéridos         12 horas    antes de las 7 de la tarde


Si toma medicamentos

- Tome como siempre sus medicamentos de todos los días, con agua, salvo que su médico le haya dicho otra cosa.
- Si usa insulina, pregúntele antes a su médico qué hacer la mañana del análisis.
- Si toma anticoagulantes, que son los medicamentos para que la sangre no forme coágulos, avísele al enfermero antes de que le saquen sangre.


Los resultados

Los resultados están en la web a los 3 días hábiles. Los sábados, los domingos y los feriados no cuentan. Por ejemplo, si le sacan sangre un jueves, están el martes siguiente.

Si su orden pide solo glucosa, que es el azúcar en la sangre, el resultado está el mismo día desde las 2 de la tarde.

Para ver los resultados necesita su cédula y una contraseña que le entregan en el mostrador. Pida ahí también la dirección de la página web.

```

### Versión B

```text

ANÁLISIS DE SANGRE
Cómo prepararse y qué traer

CUÁNDO Y DÓNDE

- De lunes a viernes, de 7 a 9:30 de la mañana. Los sábados no se hacen análisis.
- En el primer piso de la policlínica.
- No se pide hora. Se atiende por orden de llegada.
- Los niños menores de 12 años se atienden solo los lunes y los jueves, y tienen que venir con un adulto.

QUÉ TRAER

- La orden del médico. Sin la orden no se hace el análisis.
- La cédula de identidad.

EL DÍA ANTES

No haga ejercicio fuerte.

EL AYUNO

Venga con 8 horas de ayuno. Quiere decir que en las 8 horas anteriores a la extracción no puede comer ni tomar nada, salvo agua.

- Agua sí puede tomar.
- No tome café ni mate.
- No mastique chicle.

Mire su orden. Si pide triglicéridos, el ayuno es de 12 horas.

Un ejemplo. Si piensa venir a las 7 de la mañana, termine de cenar antes de las 11 de la noche. Si su orden pide triglicéridos, termine de cenar antes de las 7 de la tarde.

LOS MEDICAMENTOS

- Tome sus medicamentos de todos los días como siempre, con agua, salvo que su médico le haya indicado otra cosa.
- Si usa insulina, consulte antes con su médico qué hacer esa mañana.
- Si toma anticoagulantes, avísele al enfermero antes de la extracción.

LOS RESULTADOS

- Están a los 3 días hábiles en la web. Para verlos necesita su cédula y la contraseña que le entregan en el mostrador.
- Si el análisis es solo de glucosa, el resultado está el mismo día a partir de las 14.

```

## Case `en_technical`

**Reader.** a developer who uses git every day but has never used git bisect, and needs to find which of the last 200 commits broke a unit test.

### Source material (original text)

```text

DESCRIPTION
-----------
This command uses a binary search algorithm to find which commit in
your project's history introduced a bug. You use it by first telling
it a "bad" commit that is known to contain the bug, and a "good"
commit that is known to be before the bug was introduced. Then `git
bisect` picks a commit between those two endpoints and asks you
whether the selected commit is "good" or "bad". It continues narrowing
down the range until it finds the exact commit that introduced the
change.

In fact, `git bisect` can be used to find the commit that changed
*any* property of your project; e.g., the commit that fixed a bug, or
the commit that caused a benchmark's performance to improve. To
support this more general usage, the terms "old" and "new" can be used
in place of "good" and "bad", or you can choose your own terms. See
section "Alternate terms" below for more information.

Basic bisect commands: start, bad, good
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

As an example, suppose you are trying to find the commit that broke a
feature that was known to work in version `v2.6.13-rc2` of your
project. You start a bisect session as follows:

------------------------------------------------
$ git bisect start
$ git bisect bad                 # Current version is bad
$ git bisect good v2.6.13-rc2    # v2.6.13-rc2 is known to be good
------------------------------------------------

Once you have specified at least one bad and one good commit, `git
bisect` selects a commit in the middle of that range of history,
checks it out, and outputs something similar to the following:

------------------------------------------------
Bisecting: 675 revisions left to test after this (roughly 10 steps)
------------------------------------------------

You should now compile the checked-out version and test it. If that
version works correctly, type

------------------------------------------------
$ git bisect good
------------------------------------------------

If that version is broken, type

------------------------------------------------
$ git bisect bad
------------------------------------------------

Then `git bisect` will respond with something like

------------------------------------------------
Bisecting: 337 revisions left to test after this (roughly 9 steps)
------------------------------------------------

Keep repeating the process: compile the tree, test it, and depending
on whether it is good or bad run `git bisect good` or `git bisect bad`
to ask for the next commit that needs testing.

Eventually there will be no more revisions left to inspect, and the
command will print out a description of the first bad commit. The
reference `refs/bisect/bad` will be left pointing at that commit.

Bisect reset
~~~~~~~~~~~~

After a bisect session, to clean up the bisection state and return to
the original HEAD, issue the following command:

------------------------------------------------
$ git bisect reset
------------------------------------------------

By default, this will return your tree to the commit that was checked
out before `git bisect start`.  (A new `git bisect start` will also do
that, as it cleans up the old bisection state.)

With an optional argument, you can return to a different commit
instead:

------------------------------------------------
$ git bisect reset <commit>
------------------------------------------------

For example, `git bisect reset bisect/bad` will check out the first
bad revision, while `git bisect reset HEAD` will leave you on the
current bisection commit and avoid switching commits at all.

```

### Version A

```text

Finding the commit that broke a test with git bisect

git bisect finds the commit that introduced a bug by binary search. You give it one commit where the test fails and one earlier commit where it passed. It checks out a commit in the middle of that range, you run the test and report the result, and it halves the range again. For 200 commits that takes seven or eight test runs.


1. Start the session and mark the two ends

    $ git bisect start
    $ git bisect bad                 # the commit you are on fails the test
    $ git bisect good HEAD~200       # the test passed at this commit

Replace HEAD~200 with any commit, tag or hash where you know the test passed. If you are not sure it passed there, check that commit out and run the test before you start.

As soon as it has one bad and one good commit, git bisect checks out a commit in the middle of the range and prints something like this.

    Bisecting: 99 revisions left to test after this (roughly 7 steps)


2. Test the commit it checked out

Build the project if it needs building, then run the unit test. Report the result.

    $ git bisect good                # the test passes here
    $ git bisect bad                 # the test fails here

git bisect checks out the next commit to test and prints a smaller count.

    Bisecting: 49 revisions left to test after this (roughly 6 steps)


3. Repeat step 2 until it names the commit

Keep testing and answering good or bad. When no revisions are left to inspect, git bisect prints a description of the first bad commit. That is the commit that broke the test. The reference refs/bisect/bad is left pointing at it.


4. End the session

    $ git bisect reset

This cleans up the bisect state and returns you to the commit you had checked out before git bisect start. Until you run it, your working tree stays on the last commit git bisect checked out.

You can return to a different commit by passing it as an argument.

    $ git bisect reset bisect/bad    # check out the first bad commit
    $ git bisect reset HEAD          # stay on the commit checked out now

Running git bisect start again also cleans up the old session.

```

### Version B

```text

Find the commit that broke a test with git bisect

`git bisect` finds the commit in about 8 test runs. It is a binary search over the history. You mark the current commit as bad and the commit from 200 back as good. Git checks out a commit in the middle, you run the test there and report the result, and each answer halves the range that can still contain the commit you are looking for.


1. Start a session

Run these commands on the branch where the test fails.

    $ git bisect start
    $ git bisect bad                # the commit you are on fails the test
    $ git bisect good HEAD~200      # the test passed 200 commits back

`HEAD~200` is the commit 200 commits before the current one. You can put any tag or commit hash in its place. It must be a commit where you know the test passed, from before the test broke.

Once git has at least one bad and one good commit, it checks out a commit in the middle of that range and prints something like this.

    Bisecting: 99 revisions left to test after this (roughly 7 steps)
    [c62cc9fda828c852d04d80dd60c934b236f5e97b] Subject line of the commit


2. Test the commit and report the result

Build the checked-out version if your project needs it, and run the unit test. Then run one of these two commands.

    $ git bisect good     # the test passes
    $ git bisect bad      # the test fails

Git checks out the next commit to test and prints a new count.

    Bisecting: 49 revisions left to test after this (roughly 6 steps)

Repeat this step until git has no revisions left to test.


3. Read the answer

When no revisions are left, git prints a description of the first bad commit. That is the commit that broke the test.

    5d4e3c731c4713abbd3a0cd64ed4a37d725d3c92 is the first bad commit
    commit 5d4e3c731c4713abbd3a0cd64ed4a37d725d3c92
    Author: ...

The reference `refs/bisect/bad` now points at that commit, so `git show refs/bisect/bad` displays its changes.


4. End the session

    $ git bisect reset

This cleans up the bisection state and returns you to the commit that was checked out before `git bisect start`. A new `git bisect start` does the same, because it cleans up the old bisection state.

To return to a different commit, pass it as an argument, as in `git bisect reset <commit>`. Here are two examples.

    $ git bisect reset bisect/bad   # check out the first bad commit
    $ git bisect reset HEAD         # stay on the commit git checked out last


What these steps leave out

- A commit that cannot be tested at all, for example because it does not build. The manual covers that case under `git bisect skip`.
- `git bisect run <command>`, also in the manual. It runs your test command at each commit and reports the result for you.
- Other searches. `git bisect` can find the commit that changed any property of the project, such as the commit that fixed a bug or the one that improved a benchmark. For those you can use the terms "old" and "new" in place of "good" and "bad", or choose your own. See the section "Alternate terms" of the manual.

```

## Case `en_instructions`

**Reader.** new members of a community garden who have just been given their first plot.

### Source material (notes)

```text

Notes for instructions for new members of the community garden
- each plot is 3 m by 5 m. plot numbers are on the map on the shed door
- shed code 4719. it changes every 3 months, by email. lock the shed every time you leave, even if other people are in the garden
- watering: hoses from the two taps only before 9am or after 6pm, May to September (water company rule). watering cans any time. the taps are off November to March because of frost, so use the rainwater butts then
- grow anything except trees and invasive plants. mint only in pots. no bamboo
- no chemical pesticides or weedkillers. slug pellets only of the organic iron phosphate kind
- compost: green waste in the left-hand bays. no cooked food. diseased plants go in a bag and you take them home
- from April to October at least two thirds of your plot must be cultivated. if a plot looks neglected for 6 weeks the committee writes to you, and if nothing changes in the next 4 weeks the plot goes to the next person on the waiting list
- work days are the first Saturday of each month, 10 to 12. come to at least 3 a year
- annual fee £30, due 1 April. plots given out after 1 October pay half for that year
- questions to Ruth, the plots secretary, on the garden WhatsApp group or at work days

```

### Version A

```text

Your new plot: what you need to know

Welcome to the garden. These are the rules and routines every plot holder follows. If anything is unclear, ask Ruth, the plots secretary, on the garden WhatsApp group or at a work day.

Finding your plot
Each plot is 3 m by 5 m. The map on the shed door shows where each plot number is.

The shed
1. Open the shed with the code 4719.
2. Lock the shed every time you leave, even if other people are still in the garden.

The code changes every 3 months. You will get the new one by email.

Watering
You can use a watering can at any time of day, all year. Hoses and taps depend on the month.

- May to September. Use a hose from the two taps only before 9am or after 6pm. This is a water company rule.
- April and October. The taps are on and there is no time limit on hoses.
- November to March. The taps are turned off because of frost. Fill your watering can from the rainwater butts.

What you can grow
Grow anything you like, with these exceptions.
- No trees.
- No bamboo or other invasive plants.
- Mint only in pots, never in the ground.

Pests and weeds
Do not use chemical pesticides or weedkillers. The only slug pellets allowed are the organic kind made with iron phosphate, so check the packet before you buy.

Compost
- Put green waste in the left-hand compost bays.
- Do not put cooked food in the compost.
- Put diseased plants in a bag and take them home. They must not go in the compost.

Keeping your plot in use
From April to October, at least two thirds of your plot must be cultivated. On a 15 square metre plot, that is 10 square metres.

If a plot looks neglected for 6 weeks, the committee writes to the plot holder. If nothing changes in the 4 weeks after that, the plot goes to the next person on the waiting list.

Work days
Work days are on the first Saturday of each month, from 10am to 12 noon. Come to at least 3 a year.

Annual fee
The fee is £30 a year, due on 1 April. If you were given your plot after 1 October, you pay half, £15, for that year.

```

### Version B

```text

Getting started on your plot

This sheet covers what you need on your first visits and the garden's rules. Three sections say what the garden asks of you each year. Keep your plot cultivated, come to work days and pay the annual fee.

Find your plot

Each plot is 3 m by 5 m. The map on the shed door shows every plot with its number.

Open and lock the shed

The shed code is 4719. The code changes every 3 months, and the new one comes by email.

Lock the shed every time you leave, even if other people are still in the garden.

Water your plot

You can water with a watering can at any time.

Hoses run from the two taps. From May to September you can use a hose only before 9am or after 6pm. This is a water company rule, and it names only those months. For April and October, ask Ruth, the plots secretary, whether the same hours apply.

From November to March the taps are turned off because of frost. In those months, fill your watering can from the rainwater butts, the containers that collect rainwater.

Choose what to grow

You can grow anything except trees and invasive plants. Invasive plants are ones that spread quickly and are hard to remove. Bamboo is not allowed, and mint is allowed only in pots.

Control pests and weeds without chemicals

You must not use chemical pesticides or weedkillers. The only slug pellets allowed are the organic kind made with iron phosphate. Check the pack, which may call it ferric phosphate.

Compost your waste

Put green waste, meaning plant material from your plot, in the left-hand compost bays. Do not put cooked food in them. Put diseased plants in a bag and take them home.

Keep your plot cultivated

From April to October, at least two thirds of your plot must be cultivated. That is 10 of its 15 square metres.

If your plot looks neglected for 6 weeks, the committee writes to you. If nothing changes in the 4 weeks after that, your plot goes to the next person on the waiting list.

Come to work days

Work days are on the first Saturday of each month, from 10am to 12 noon. On a work day, members look after the garden together. Come to at least 3 a year.

Pay the annual fee

The annual fee is £30 and is due on 1 April. If you were given your plot after 1 October, you pay half, £15, for that year.

Ask Ruth

Take your questions to Ruth on the garden WhatsApp group or at a work day.

```

