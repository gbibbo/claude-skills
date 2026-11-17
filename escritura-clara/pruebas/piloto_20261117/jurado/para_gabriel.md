# Lectura a ciegas del piloto 3

Son cuatro casos. En cada uno hay un lector, el material de partida y dos versiones, A y B. Una la escribió un agente con la skill y la otra el mismo modelo sin ella. El archivo no dice cuál es cuál, y el orden cambia de un caso a otro.

Para cada caso, decí cuál preferís para ese lector, A, B o empate, y por qué en una línea. Las respuestas se decodifican con `clave_gabriel.json`, que tiene un orden propio, distinto del de ChatGPT.

## Caso `es_ley`

**Lector.** una persona que compró unos auriculares por internet a una tienda con sede en España, los recibió hace cinco días, los abrió y no le gustan. Quiere saber si los puede devolver sin dar motivos y hasta qué día tiene. No es abogada.

### Material de partida (texto original)

```text

Artículo 102. Derecho de desistimiento.

1. Salvo las excepciones previstas en el artículo 103, el consumidor o usuario tendrá derecho a desistir del contrato durante un periodo de catorce días naturales sin indicar el motivo y sin incurrir en ningún coste distinto de los previstos en los artículos 107.2 y 108.

En el caso de los contratos celebrados en el contexto de visitas no solicitadas efectuadas por el empresario en el domicilio del consumidor o usuario o de excursiones organizadas por el empresario con el objetivo o efecto de promocionar o vender bienes o servicios, el plazo de desistimiento se amplía a treinta días naturales.

2. Serán nulas de pleno derecho las cláusulas que impongan al consumidor y usuario una penalización por el ejercicio de su derecho de desistimiento o la renuncia al mismo.

Seleccionar redacción:

Última actualización, publicada el 03/11/2021, en vigor a partir del 28/05/2022.

Modificación publicada el 28/03/2014, en vigor a partir del 29/03/2014.

Texto original, publicado el 30/11/2007, en vigor a partir del 01/12/2007.

Artículo 103. Excepciones al derecho de desistimiento.

El derecho de desistimiento no será aplicable a los contratos que se refieran a:

a) La prestación de servicios, una vez que el servicio haya sido completamente ejecutado, y si el contrato impone al consumidor o usuario una obligación de pago, cuando la ejecución haya comenzado, con previo consentimiento expreso del consumidor o usuario y con el conocimiento por su parte de que, una vez que el empresario haya ejecutado íntegramente el contrato, habrá perdido su derecho de desistimiento.

b) El suministro de bienes o la prestación de servicios cuyo precio dependa de fluctuaciones del mercado financiero que el empresario no pueda controlar y que puedan producirse durante el periodo de desistimiento.

c) El suministro de bienes confeccionados conforme a las especificaciones del consumidor y usuario o claramente personalizados.

d) El suministro de bienes que puedan deteriorarse o caducar con rapidez.

e) El suministro de bienes precintados que no sean aptos para ser devueltos por razones de protección de la salud o de higiene y que hayan sido desprecintados tras la entrega.

f) El suministro de bienes que después de su entrega y teniendo en cuenta su naturaleza se hayan mezclado de forma indisociable con otros bienes.

g) El suministro de bebidas alcohólicas cuyo precio haya sido acordado en el momento de celebrar el contrato de venta y que no puedan ser entregadas antes de 30 días, y cuyo valor real dependa de fluctuaciones del mercado que el empresario no pueda controlar.

h) Los contratos en los que el consumidor y usuario haya solicitado específicamente al empresario que le visite para efectuar operaciones de reparación o mantenimiento urgente; si, en esa visita, el empresario presta servicios adicionales a los solicitados específicamente por el consumidor o suministra bienes distintos de las piezas de recambio utilizadas necesariamente para efectuar las operaciones de mantenimiento o reparación, el derecho de desistimiento debe aplicarse a dichos servicios o bienes adicionales.

i) El suministro de grabaciones sonoras o de vídeo precintadas o de programas informáticos precintados que hayan sido desprecintados por el consumidor y usuario después de la entrega.

j) El suministro de prensa diaria, publicaciones periódicas o revistas, con la excepción de los contratos de suscripción para el suministro de tales publicaciones.

k) Los contratos celebrados mediante subastas públicas.

l) El suministro de servicios de alojamiento para fines distintos del de servir de vivienda, transporte de bienes, alquiler de vehículos, comida o servicios relacionados con actividades de esparcimiento, si los contratos prevén una fecha o un periodo de ejecución específicos.

m) El suministro de contenido digital que no se preste en un soporte material cuando la ejecución haya comenzado y, si el contrato impone al consumidor o usuario una obligación de pago, cuando se den las siguientes condiciones:

1.º El consumidor o usuario haya otorgado su consentimiento previo para iniciar la ejecución durante el plazo del derecho de desistimiento.

2.º El consumidor o usuario haya expresado su conocimiento de que, en consecuencia, pierde su derecho de desistimiento; y

3.º El empresario haya proporcionado una confirmación con arreglo al artículo 98.7 o al artículo 99.2.

Seleccionar redacción:

Última actualización, publicada el 03/11/2021, en vigor a partir del 28/05/2022.

Modificación publicada el 28/03/2014, en vigor a partir del 29/03/2014.

Texto original, publicado el 30/11/2007, en vigor a partir del 01/12/2007.

Artículo 104. Plazo para el ejercicio del derecho de desistimiento.

Sin perjuicio de lo dispuesto en el artículo 105, el plazo de desistimiento concluirá a los catorce días naturales o, en su caso, a los treinta días naturales, contados a partir de:

a) El día de la celebración del contrato, en el caso de los contratos de servicios.

b) El día que el consumidor y usuario o un tercero por él indicado, distinto del transportista, adquiera la posesión material de los bienes solicitados, en el caso de los contratos de venta, o bien:

1.º En caso de entrega de múltiples bienes encargados por el consumidor o usuario en el mismo pedido y entregados por separado, el día que el consumidor o usuario o un tercero por él indicado, distinto del transportista, adquiera la posesión material del último de los bienes.

2.º En caso de entrega de un bien compuesto por múltiples componentes o piezas, el día que el consumidor o usuario o un tercero por él indicado, distinto del transportista, adquiera la posesión material del último componente o pieza.

3.º En caso de contratos para la entrega periódica de bienes durante un plazo determinado, el día que el consumidor o usuario o un tercero por él indicado, distinto del transportista, adquiera la posesión material del primero de esos bienes.

c) En el caso de los contratos para el suministro de agua, gas o electricidad –cuando no estén envasados para la venta en un volumen delimitado o en cantidades determinadas–, o de calefacción mediante sistemas urbanos o de contenido digital que no se preste en un soporte material, el día en que se celebre el contrato.

Seleccionar redacción:

Última actualización, publicada el 03/11/2021, en vigor a partir del 28/05/2022.

Modificación publicada el 28/03/2014, en vigor a partir del 29/03/2014.

Texto original, publicado el 30/11/2007, en vigor a partir del 01/12/2007.

```

### Versión A

```text

¿Puedes devolver los auriculares sin dar motivos?

Sí. La ley te da 14 días, contados desde que los recibiste, para echarte atrás de la compra sin dar ningún motivo. Es lo que la ley llama derecho de desistimiento. Los recibiste hace cinco días, así que estás dentro del plazo. Haberlos abierto solo importa si venían precintados, por una excepción que se explica más abajo.


Hasta qué día tienes

Los 14 días son naturales. Cuentan todos los del calendario, también los sábados, los domingos y los festivos. Se cuentan a partir del día en que recibiste los auriculares tú, o la persona que indicaste para recogerlos. El transportista no cuenta como esa persona.

Estos artículos no aclaran si el día de la entrega es ya el primero de los 14 o si se empieza a contar al día siguiente. Por eso hay dos fechas posibles, con un día de diferencia. Si te llegaron un día 3, el plazo acaba el día 16 con la primera cuenta y el día 17 con la segunda. Guíate por la más temprana y no corres riesgo. Como te llegaron hace cinco días, esa fecha segura es dentro de ocho días.

Si en el mismo pedido compraste otros productos y llegaron por separado, el plazo se cuenta desde el día en que recibiste el último. Si un producto llega en varias piezas, se cuenta desde el día en que recibiste la última pieza.

El artículo 104 fija este plazo con una salvedad, lo que dispone el artículo 105 de la misma ley. Ese artículo no está entre los que aquí se explican. Trata el caso en que la tienda no informó del derecho de desistimiento.


Cuándo no podrías devolverlos

La ley tiene excepciones. Dos pueden afectar a unos auriculares.

1. Productos precintados. No hay derecho de desistimiento sobre un producto precintado que no se puede devolver por razones de higiene o de protección de la salud, si se le quitó el precinto después de la entrega. Un precinto es un cierre que hay que romper para abrir el producto.

   - Si tus auriculares no traían precinto, esta excepción no te afecta, aunque hayas abierto la caja.
   - Si lo traían y lo rompiste, la tienda podría negarse a la devolución por este motivo. La ley no dice qué productos no se pueden devolver por higiene, ni nombra los auriculares. En ese caso estos artículos no alcanzan para saber quién tiene razón, y puedes consultarlo en una oficina de consumo.

2. Productos a medida. Tampoco hay derecho de desistimiento sobre un producto hecho según tus indicaciones o claramente personalizado. Sería el caso de unos auriculares con un grabado que encargaste.


Qué te puede costar

Los únicos costes que te pueden tocar por desistir son los que prevén los artículos 107.2 y 108 de la misma ley. Esos artículos tampoco están aquí. Tratan de los gastos de envío y de lo que pasa cuando el producto pierde valor por el uso, así que conviene que los leas antes de enviar el paquete.

Si las condiciones de la tienda te imponen una penalización por desistir, o te hacen renunciar a este derecho, esa cláusula es nula. Es como si no estuviera escrita.


Lo que estos artículos no dicen

No explican qué hay que hacer exactamente antes de que acabe el plazo, si basta con avisar a la tienda o si el paquete tiene que estar ya enviado. Lo regulan otros artículos de la misma ley. Lo prudente es avisar a la tienda por escrito cuanto antes, sin esperar al último día, y guardar una copia del aviso.


Lo que estos artículos regulan además

Son reglas que no afectan a una compra como la tuya y que aquí no se explican.

- Un plazo de 30 días naturales para las ventas hechas en visitas a domicilio que el cliente no pidió o en excursiones organizadas por el vendedor.
- Desde cuándo se cuenta el plazo en los servicios, en las entregas periódicas, en los suministros de agua, gas, electricidad y calefacción y en el contenido digital.
- Las demás excepciones. Se refieren a servicios ya prestados, productos con precio ligado a los mercados financieros, productos que caducan pronto o que se mezclaron con otros, ciertas bebidas alcohólicas, reparaciones urgentes a domicilio, grabaciones y programas informáticos precintados, prensa, subastas públicas, servicios de alojamiento, transporte, alquiler de vehículos, comida y ocio con fecha fijada, y contenido digital.


Fuente. Artículos 102, 103 y 104 del Real Decreto Legislativo 1/2007, Ley General para la Defensa de los Consumidores y Usuarios. Esta explicación no reemplaza el texto de la ley.

```

### Versión B

```text

Devolver unos auriculares comprados por internet

Sí, puedes devolverlos sin dar ningún motivo. Tienes catorce días naturales desde el día en que los recibiste. Como te llegaron hace cinco días, te quedan nueve.

La ley llama a esto derecho de desistimiento. Con ese nombre lo vas a encontrar en las condiciones de la tienda.


Hasta qué día tienes

Los días naturales son todos los del calendario, también sábados, domingos y festivos.

El plazo empieza el día en que tuviste el paquete en la mano, tú o la persona que indicaste para recogerlo. No empieza el día de la compra ni mientras el paquete estaba en manos del transportista. Si los auriculares te llegaron un día 3, el plazo termina el día 17.

Si en el mismo pedido venían más cosas y llegaron en paquetes separados, el plazo empieza el día en que recibiste el último paquete.


Haberlos abierto

Abrir la caja no te quita el derecho por sí solo. La ley enumera las compras que no se pueden devolver, y solo dos de esos casos podrían afectar a unos auriculares.

- Que los hayan fabricado según tus indicaciones o estén claramente personalizados, por ejemplo con tu nombre grabado.
- Que vinieran precintados, que no sean aptos para devolverse por razones de salud o de higiene y que les hayas quitado el precinto después de recibirlos. La ley no dice qué productos entran en este caso y no nombra los auriculares. Si la tienda rechaza la devolución, este es el punto que podría alegar.

Los demás casos de la lista no tienen que ver con unos auriculares. Tratan de servicios, de productos que caducan pronto, de prensa o de contenido digital, entre otros.


Qué te puede costar

La tienda no puede penalizarte por devolver. Si sus condiciones te imponen una penalización, o dicen que al comprar renunciaste a este derecho, esa cláusula es nula y no te obliga.

Los únicos costes que la ley admite son los de sus artículos 107.2 y 108. Esos dos artículos no están entre los que resume este texto, así que léelos o pregunta a la tienda antes de enviar el paquete.


Lo que este texto no cubre

Los artículos resumidos aquí no explican cómo se comunica la devolución a la tienda ni cuándo te devuelven el dinero. Búscalo en las condiciones de devolución de la tienda.


Fuente

Artículos 102, 103 y 104 del Real Decreto Legislativo 1/2007, Ley General para la Defensa de los Consumidores y Usuarios. Texto consolidado del BOE (BOE-A-2007-20555), redacción en vigor desde el 28 de mayo de 2022.

```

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

### Versión B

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

## Case `en_admin`

**Reader.** a traveller who booked a flight with a U.S. airline. The airline later gave the flight a new number and rebooked them on it, with the same departure time. They want to know whether they can still get a refund as if the flight had been cancelled.

### Source material (original text)

```text

Airline Refunds and Other Consumer Protections

SUMMARY: The U.S. Department of Transportation (Department or DOT) is extending its current enforcement discretion, announced on December 5, 2025, regarding specific refund regulations. Under current regulations, a flight assigned a different flight number than was active at the time of ticket purchase is considered a "cancelled flight," making the consumer eligible for a prompt refund and related notifications. The Department is extending its discretion to not enforce these requirements for renumbered flights, provided that the passenger is rebooked on a flight with a new number and the flight operates without any "significant change or delay" as defined in its regulations. This extension provides the Department with the necessary time to complete the pending rulemaking addressing the definition of a flight cancellation.

```

### Version A

```text

Can you get a refund because your flight got a new number?

On paper yes, but you cannot count on it. The refund rule still covers your flight. The U.S. Department of Transportation (DOT) has decided not to enforce that rule in a case like yours, as long as the flight operates without a significant change or delay.

Under current DOT regulations, a flight that is given a different number from the one it had when you bought your ticket counts as a "cancelled flight". That makes you eligible for a prompt refund and for the related notifications.

The DOT has not changed those regulations. On December 5, 2025 it announced that it would not enforce the refund and notification requirements for renumbered flights, and it has now extended that decision ("Airline Refunds and Other Consumer Protections", Federal Register document 2026-13675). The decision applies when two conditions are met.

1. The airline rebooked you on a flight with a new number. This is your case.
2. The flight operates without any "significant change or delay", as the DOT's regulations define that term.

When both are met, an airline that does not refund you faces no action from the DOT. You can still ask the airline for the refund, because the regulations still make you eligible.

The second condition is the open one. The same departure time does not settle it, for two reasons. First, the condition looks at how the flight actually operates, so a significant delay on the day of travel would count. Second, the summary of the DOT document does not give the definition of "significant change or delay", so it does not say which other changes to your flight would count. The definition is in the DOT's refund regulations, in title 14 of the Code of Federal Regulations, part 260. If your flight has a significant change or delay under that definition, the DOT's decision not to enforce does not cover it.

The summary gives no end date for the extension. The DOT says the extension gives it the time it needs to finish a pending rule on what counts as a flight cancellation, so the answer may change when that rule is finished.

```

### Version B

```text

Can you get a refund when the airline only changed your flight number?

Probably not, as long as the renumbered flight runs without a significant change or delay. The regulation that treats your flight as cancelled is still in force, but the U.S. Department of Transportation (DOT) has decided not to enforce it in a situation like yours. An airline that refuses the refund in that situation will not face action from DOT.


What the regulation says

Under current DOT regulations, a flight that is given a different flight number from the one it had when you bought your ticket counts as a "cancelled flight". A cancelled flight makes you eligible for a prompt refund and for related notifications.


What DOT has decided

On December 5, 2025, DOT announced that it would use its discretion not to enforce those requirements for renumbered flights. This notice extends that decision. The decision covers a renumbered flight only when both of these are true.

1. The airline rebooked you on the flight with the new number.
2. That flight operates without a "significant change or delay", as DOT's regulations define that term.


What this means for you

You meet the first condition. An unchanged departure time points toward the second, but it does not settle it. The summary of the notice does not spell out what counts as a significant change or delay. The definition is in DOT's refund regulations, and a flight can change in other ways than its departure time. The condition also depends on how the flight actually operates, which you will only know on the day.

If your flight does end up with a significant change or delay, DOT's decision not to enforce no longer covers the airline.

You can still ask the airline for the refund. The notice limits what DOT will enforce. It does not tell airlines to refuse.


How long this lasts

The decision is temporary. DOT extended it to have time to finish a pending rulemaking on the definition of a flight cancellation. The summary gives no end date and does not say what the new definition will be.

```

## Case `en_report`

**Reader.** the community services committee of a small town council, which must decide whether to open the public library on Sunday afternoons. Not librarians.

### Source material (notes)

```text

Notes for a report to the committee on Sunday opening at the library
- the library opens Monday to Saturday. in the last survey 250 of 412 responses (61%) asked for Sunday opening, most for 1pm to 5pm
- proposal: open Sundays 1pm to 5pm for a one-year trial. 48 Sundays a year (closed on 4 holiday Sundays)
- each Sunday needs 2 staff for 4 hours, at the Sunday rate of £19.50 an hour (weekday rate £15)
- heating and lighting about £35 per Sunday
- self-service issue and return machines work without staff. no security guard needed, the building is alarmed
- a similar town, Ashby, ran the same trial and had 90 to 140 visits per Sunday, mostly families and students. our weekday average is 210 visits
- this year's budget line for service improvements has £12,000 unspent
- the head librarian recommends a 6-month trial first, then a decision on the rest of the year

```

### Version A

```text

Sunday afternoon opening at the library
Report to the Community Services Committee

The library now opens from Monday to Saturday. The proposal is to open it on Sundays too, from 1pm to 5pm, for a one-year trial. The trial would cost an estimated £9,168. This year's budget line for service improvements has £12,000 unspent, which is more than the trial would cost. The head librarian recommends a six-month trial first, followed by a decision on the rest of the year.

The options

Option                   Sundays open   Cost at £191 a Sunday   Left of the £12,000
One-year trial           48             £9,168                  £2,832
Six-month trial first    24             £4,584                  £7,416

The one-year trial is the proposal. Its 48 Sundays leave out 4 holiday Sundays, when the library would stay closed.

The six-month trial is the head librarian's recommendation. Its figures assume that half of the 48 Sundays fall in those six months. If the committee then continued for the rest of the year, the total would be the same £9,168.

The six-month trial commits half the money. It would also let the committee take its second decision with the library's own Sunday visit numbers. Today the only numbers come from another town.

The third option is to keep the present opening days, at no cost.

Where the £191 a Sunday comes from

Staff, 2 people for 4 hours at £19.50 an hour    £156
Heating and lighting, about                       £35
Total for one Sunday                             £191

The £19.50 is the Sunday pay rate. The weekday rate is £15.

No security guard is needed, because the building is alarmed. The self-service machines for borrowing and returning books work without staff.

What residents asked for

In the last survey, 250 of 412 responses (61%) asked for Sunday opening. Most of them asked for 1pm to 5pm, the hours proposed.

How many visits to expect

The library has no Sunday visit numbers of its own. Ashby, a similar town, ran the same trial and had from 90 to 140 visits per Sunday, mostly from families and students. The library here averages 210 visits on a weekday.

If Sundays here drew the same numbers as Ashby's, each visit would cost from £1.36 to £2.12. That is £191 divided by 140 visits and by 90 visits.

What this report does not cover

The information behind this report leaves three questions open.

- When the trial would start. The £12,000 is in this year's budget. If part of the trial fell in the next budget year, the committee would need to confirm how that part is paid for.
- Whether Ashby kept Sunday opening after its trial.
- Why the head librarian recommends six months first.

```

### Version B

```text

Opening the library on Sunday afternoons
Report to the Community Services Committee

1. The decision

The committee is asked to decide whether the library should open on Sundays from 1pm to 5pm as a trial. If the answer is yes, there are two ways to run it.

Option A. A one-year trial, as proposed. The library would open on 48 Sundays at a cost of £9,168.

Option B. A six-month trial, followed by a decision on the rest of the year. The head librarian recommends this option. The library would open on about 24 Sundays at a cost of about £4,600.

This year's budget for service improvements has £12,000 unspent, which is enough for either option.

2. Why Sunday opening is being considered

The library opens from Monday to Saturday. In the last survey, 250 of the 412 responses (61%) asked for Sunday opening, and most of those asked for 1pm to 5pm.

3. What it would cost

Each Sunday would cost about £191.

  Staff, 2 people for 4 hours at £19.50 an hour      £156
  Heating and lighting                               about £35
  Total per Sunday                                   about £191

Staff are paid £19.50 an hour on Sundays, compared with £15 on weekdays. No security guard is included, because the building is alarmed. Visitors would borrow and return books at the self-service machines, which work without staff.

The library would stay closed on the 4 Sundays that fall on holidays, so a full year means 48 Sundays.

  Option A, 48 Sundays       £9,168      leaves £2,832 of the £12,000
  Option B, about 24 Sundays about £4,600  leaves about £7,400 of the £12,000

The exact figure for Option B depends on how many of the 4 holiday Sundays fall within the six months.

One point needs checking before a start date is set. The £12,000 belongs to this year's budget. A one-year trial will run past the end of the budget year, and a six-month trial may do so too, depending on when it starts. The committee should confirm that the money can be carried forward.

4. How many people might come

We have no Sunday figures of our own. The best guide is Ashby, a similar town that ran the same trial. Ashby had between 90 and 140 visits each Sunday, mostly from families and students. For comparison, our library averages 210 visits on a weekday.

If our Sundays matched Ashby's, each visit would cost the council between about £1.40 and £2.10.

5. Comparing the two options

Option A commits £9,168 now and gives a full year of visit figures, covering every season, before the committee looks at the question again.

Option B commits about half that sum. After six months the committee would have the library's own visit figures and could decide on the second half of the year using them, with about £7,400 still unspent. If the committee then chose to continue, the total cost over the year would be the same as Option A.

```

