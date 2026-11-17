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

## Caso `es_decreto`

**Lector.** una artesana de Montevideo que vende sus piezas en un puesto de 6 metros cuadrados en una feria vecinal, trabaja sola y le vende solo a particulares. Quiere saber si puede pagar monotributo y qué condiciones tiene que cumplir. No es contadora.

### Material de partida (texto original)

```text

Decreto N° 199/007. Reglamentación de la Ley N° 18.083, relativo al Monotributo.

Artículo 2. Aspecto subjetivo. Son contribuyentes del tributo:
a) Las empresas unipersonales, incluidas aquellas en las que el
titular ejerza la actividad con su cónyuge o concubino
colaborador, siempre que no tengan más de un dependiente.
b) Las sociedades de hecho integradas por un máximo de dos socios,
sin dependientes.
c) Las sociedades de hecho integradas exclusivamente por familiares,
con hasta un cuarto grado de consanguinidad o un segundo de
afinidad, siempre que el número de socios no supere a tres y no
tengan dependientes.
El número de dependientes referidos en los literales anteriores, podrá
elevarse hasta tres en el período comprendido entre el 1° de diciembre de
cada año, y el 6 de enero del año inmediato siguiente, excepto para el
sector de producción artesanal de ladrillos y bloques, cuyo período de
zafra estará comprendido entre el 1° de setiembre de cada año y el 30 de
abril del año inmediato siguiente. (*)
En el caso de pescadores artesanales, el número de dependientes podrá
elevarse hasta tres en los períodos de zafra determinados por la Dirección
Nacional de Recursos Acuáticos (DINARA) del Ministerio de Ganadería,
Agricultura y Pesca, en razón de la zona de captura y la variedad de
especies. El término pescador artesanal comprende a quienes desarrollen la
actividad en una única embarcación con una capacidad de hasta 4 TRB
(Toneladas de Registro Bruto). (*)
Sin perjuicio de lo dispuesto en el inciso anterior, el Ministerio de
Economía y Finanzas podrá, previo informe favorable del Ministerio de
Trabajo y Seguridad Social, el Banco de Previsión Social y la Dirección
General Impositiva, incluir en el citado régimen de excepción a aquellos
sujetos que desarrollen actividades zafrales en períodos distintos al
establecido en el citado inciso.

Artículo 3. Aspecto objetivo. Solamente podrán optar por el régimen a que refiere el
artículo 1º del presente decreto, los sujetos referidos en el artículo
anterior que cumplan simultáneamente con las siguientes condiciones:
a) Los ingresos derivados de la actividad no superen en el ejercicio
el 60% (sesenta por ciento) del límite establecido en el literal E
del artículo 52 Título 4 del Texto Ordenado 1996, para los sujetos
comprendidos en el literal a) del artículo anterior. Para los
sujetos comprendidos en los literales b) y c) de dicho artículo,
el límite ascenderá al 100% (cien por ciento) del monto establecido
en el referido literal E.
En el caso de prestación de servicios de turismo rural, no se computarán
los ingresos provenientes de la explotación agropecuaria, cuando tales
servicios sean prestados por una entidad diferente al titular de dicha
explotación agropecuaria. (*)
A los solos efectos de la determinación del monto a que refiere el presente literal, los ingresos que se originen en operaciones cuya contraprestación se efectúe mediante la utilización de tarjetas de crédito, tarjetas de débito, instrumentos de dinero electrónico y los instrumentos análogos establecidos en el artículo 4° del Decreto N° 203/014 de 22 de julio de 2014, se computarán de acuerdo a la siguiente escala:
A) 40% (cuarenta por ciento) para las operaciones efectuadas
entre el 1° de enero y el 31 de diciembre de 2017;
B) 60% (sesenta por ciento) para las operaciones efectuadas
entre el 1° de enero y el 31 de diciembre de 2018;
C) 80% (ochenta por ciento) para las operaciones efectuadas
entre el 1° de enero y el 31 de diciembre de 2019. (*)
b) Desarrollen actividades de reducida dimensión económica, y no
realicen la explotación de más de un puesto o de un pequeño local,
en forma simultánea. La rotación entre diferentes localizaciones
físicas - ya sea puesto o local- no excluye el amparo en régimen
de monotributo, salvo que se verifique la simultaneidad del
ejercicio de la actividad.
c) Ejerzan una única actividad sujeta a afiliación patronal; salvo
los productores rurales que complementen los ingresos derivados de
la producción de bienes en estado natural provenientes de su
establecimiento, con la enajenación en forma accesoria de otros
bienes agropecuarios, en estado natural o sometidos a algún
proceso artesanal.
d) Enajenen bienes y presten servicios exclusivamente a consumidores
finales.

Artículo 4. Reducida dimensión económica. Sin perjuicio de las disposiciones
especiales que se establezcan se entiende por empresas de reducida
dimensión económica, aquellas cuyos activos en ningún momento del
ejercicio superen el 50% (cincuenta por ciento) del monto a que refiere
el literal E) del artículo 52 Título 4 del Texto Ordenado 1996.
No estarán incluidas en la definición de reducida dimensión económica:
a) Las empresas que comercialicen prendas de vestimenta en centros
comerciales, expo ferias y similares.
b) Las empresas prestadoras de servicios de transporte terrestre de
pasajeros. (*)
En el caso de prestación de servicios de turismo rural, se entiende por
empresa de reducida dimensión económica aquella cuyos bienes muebles
afectados directamente a dicha actividad, no superen el 50% (cincuenta por
ciento) del monto a que refiere el literal E) del artículo 52 Título 4 del
Texto Ordenado de 1996. (*)

Artículo 5. Puesto. Se entiende por puesto a toda unidad económica con localización
en la vía pública o en espacios públicos, ya sea en forma ambulante o
estable, cuya superficie ocupada no supere los 15 mt² (quince metros
cuadrados).

```

### Versión A

```text

¿Podés pagar monotributo con tu puesto en la feria?

Por lo que contás, tu forma de trabajar encaja con el monotributo. Para poder optar te falta confirmar cuatro cosas más, porque el decreto exige todas las condiciones a la vez. Dos de ellas son topes de plata.


Lo que ya cumplís

- Trabajás sola. El monotributo es para empresas unipersonales, que son los negocios de una sola persona, con un empleado como máximo.
- Tenés un solo puesto y mide 6 m². Para el decreto un puesto es un lugar de venta en la calle o en un espacio público, fijo o ambulante, que ocupa hasta 15 m².
- Le vendés solo a particulares. El decreto exige venderle únicamente a consumidores finales, o sea a quien compra para sí.


Lo que te falta confirmar

1. Cuánto ingresa en el año. Los ingresos del puesto no pueden pasar en el año el 60 % de un monto que fija otra norma.

2. Cuánto vale lo que tiene tu negocio. El decreto habla de activos, que son las herramientas, los materiales, las piezas terminadas y la plata del negocio. En ningún momento del año pueden pasar el 50 % de ese mismo monto.

3. Que el puesto sea tu único negocio. El decreto pide una única actividad con afiliación patronal, que es la que se tiene en el BPS como titular de un negocio. Si tenés otro negocio propio además del puesto, no cumplís.

4. Qué vendés. Quedan afuera quienes venden prendas de vestir en centros comerciales, expo ferias y lugares similares. Si tus piezas son ropa, preguntá si tu feria vecinal cuenta como uno de esos lugares, porque el decreto no lo aclara. Si hacés otra cosa, este punto no te toca.


El monto de los puntos 1 y 2

El decreto no da la cifra en pesos. Remite al literal E del artículo 52 del Título 4 del Texto Ordenado 1996. Pedí en la DGI o en el BPS el monto vigente de ese literal. Después calculá el 60 % para comparar con tus ingresos y el 50 % para comparar con tus activos.

Si cobrás con tarjeta de débito, tarjeta de crédito o dinero electrónico, preguntá también cómo se cuentan esas ventas. El decreto contaba solo una parte de ellas para el tope de ingresos, pero fija los porcentajes solo para 2017, 2018 y 2019. No dice qué pasa con las ventas posteriores.


Para seguir cumpliendo más adelante

- Podés llevar el puesto a otras ferias en días distintos. Lo que no podés es tener dos puestos funcionando al mismo tiempo.
- Podés trabajar con tu cónyuge o concubino como colaborador y tener un empleado. Entre el 1° de diciembre y el 6 de enero podés tener hasta tres empleados.
- Si empezás a venderle a comercios o empresas, dejás de cumplir.


Fuente

Decreto N° 199/007, reglamentación del monotributo, artículos 2 a 5. Texto publicado por IMPO.

```

### Versión B

```text

¿Podés pagar monotributo con tu puesto en la feria?

Sí, si además de lo que contás se cumplen tres cosas. Tus ingresos y los bienes de tu negocio no pueden pasar ciertos topes, y la artesanía tiene que ser tu único negocio propio. Con lo que contás ya cumplís las otras cuatro condiciones del decreto. Si lo que vendés son prendas de vestir, hay además una duda que conviene aclarar antes.

El monotributo es una opción. Para elegirla hay que cumplir todas las condiciones a la vez.


Lo que ya cumplís

- Trabajás sola. Para el decreto tu negocio es una empresa unipersonal, o sea, de un solo dueño. Las empresas unipersonales pueden pagar monotributo si tienen un empleado como máximo.
- Tenés un solo puesto. No se puede atender más de un puesto o de un pequeño local al mismo tiempo.
- Tu puesto mide 6 m². Para el decreto un puesto es cualquier lugar de trabajo ubicado en la vía pública o en un espacio público, fijo o ambulante, que ocupe 15 m² como máximo.
- Les vendés solo a particulares. El decreto exige vender únicamente a consumidores finales, o sea, a quien compra para sí. Dejarías de cumplirlo si le vendieras, por ejemplo, a un comercio que revende tus piezas.


Lo que tenés que comprobar

1. Tus ingresos. Los ingresos de tu actividad en el ejercicio no pueden pasar el 60% de un monto de referencia, que se explica más abajo. Los ingresos son lo que cobrás por tus ventas, no lo que te queda de ganancia. El ejercicio es el año contable de tu negocio. Las ventas cobradas con tarjeta de crédito, tarjeta de débito o dinero electrónico tuvieron una rebaja en esta cuenta, pero el decreto la fija solo para las operaciones de 2017, 2018 y 2019.

2. Los bienes de tu negocio. El decreto pide que la actividad sea de «reducida dimensión económica». Lo es si los activos de tu negocio no pasan el 50% del mismo monto de referencia en ningún momento del ejercicio. Los activos son todo lo que el negocio tiene, como herramientas, materiales, mercadería y dinero. El decreto avisa que puede haber disposiciones especiales que establezcan otra cosa.

3. Que sea tu único negocio propio. Solo podés tener una «actividad sujeta a afiliación patronal», es decir, una sola actividad por la que estés afiliada al BPS como dueña de una empresa. Si además de la artesanía tenés otro negocio propio, no cumplís.

4. Si vendés ropa. El decreto deja afuera a las empresas que venden prendas de vestimenta «en centros comerciales, expo ferias y similares», y no dice si una feria vecinal está entre esos «similares». Si tus piezas son prendas de vestir, consultalo en el BPS o en la DGI antes de inscribirte. Si no lo son, esta exclusión no te afecta.


Cuánto es el monto de referencia

El decreto no da la cifra. Remite al límite del literal E del artículo 52 del Título 4 del Texto Ordenado 1996, que es una norma de impuestos. Para saber cuánto es hoy en pesos, preguntá por ese límite en el BPS o en la DGI. Con ese número calculás el 60% para los ingresos y el 50% para los activos.


Lo que podés hacer sin dejar de cumplir

- Tomar un empleado. Entre el 1° de diciembre y el 6 de enero podés tener hasta tres.
- Trabajar con tu cónyuge o concubino como colaborador.
- Cambiar de feria o rotar entre distintos lugares, siempre que no atiendas dos puestos al mismo tiempo.


Lo que estos artículos no dicen

No dicen cuánto se paga de monotributo ni cómo se hace la inscripción.


Lo que estos artículos regulan además

Son casos distintos del tuyo y acá no se explican. Tratan de las sociedades de hecho, que tienen su propio tope de ingresos, de los ladrilleros, los pescadores artesanales y otras actividades zafrales, del turismo rural, de los productores rurales y del transporte terrestre de pasajeros.


Fuente. Decreto N° 199/007, artículos 2 a 5. Esta explicación no reemplaza el texto del decreto.

```

## Caso `es_tecnico`

**Lector.** un estudiante de programación que usa git add y git commit desde hace un mes. Acaba de hacer un commit y se dio cuenta de que se olvidó de agregar un archivo. Quiere arreglarlo sin crear un segundo commit. Lee la documentación en español.

### Material de partida (texto original)

```text

Deshacer Cosas

En cualquier momento puede que quieras deshacer algo.
Aquí repasaremos algunas herramientas básicas usadas para deshacer cambios que hayas hecho.
Ten cuidado, a veces no es posible recuperar algo luego que lo has deshecho.
Esta es una de las pocas áreas en las que Git puede perder parte de tu trabajo si cometes un error.

Uno de las acciones más comunes a deshacer es cuando confirmas un cambio antes de tiempo y olvidas agregar algún archivo, o te equivocas en el mensaje de confirmación.
Si quieres rehacer la confirmación, puedes reconfirmar con la opción --amend:

    $ git commit --amend

Este comando utiliza tu área de preparación para la confirmación.
Si no has hecho cambios desde tu última confirmación (por ejemplo, ejecutas este comando justo después de tu confirmación anterior), entonces la instantánea lucirá exactamente igual y lo único que cambiarás será el mensaje de confirmación.

Se lanzará el mismo editor de confirmación, pero verás que ya incluye el mensaje de tu confirmación anterior.
Puedes editar el mensaje como siempre y se sobreescribirá tu confirmación anterior.

Por ejemplo, si confirmas y luego te das cuenta que olvidaste preparar los cambios de un archivo que querías incluir en esta confirmación, puedes hacer lo siguiente:

    $ git commit -m 'initial commit'
    $ git add forgotten_file
    $ git commit --amend

Al final terminarás con una sola confirmación - la segunda confirmación reemplaza el resultado de la primera.

Deshacer un Archivo Preparado

Las siguientes dos secciones demuestran cómo lidiar con los cambios de tu área de preparación y tú directorio de trabajo.
Afortunadamente, el comando que usas para determinar el estado de esas dos áreas también te recuerda cómo deshacer los cambios en ellas.
Por ejemplo, supongamos que has cambiado dos archivos y que quieres confirmarlos como dos cambios separados, pero accidentalmente has escrito git add * y has preparado ambos.
¿Cómo puedes sacar del área de preparación uno de ellos?
El comando git status te recuerda cómo:

    $ git add .
    $ git status
    On branch master
    Changes to be committed:
      (use "git reset HEAD <file>..." to unstage)
    
        renamed:    README.md -> README
        modified:   CONTRIBUTING.md

Justo debajo del texto “Changes to be committed” (“Cambios a ser confirmados”, en inglés), verás que dice que uses git reset HEAD <file>... para deshacer la preparación.
Por lo tanto, usemos el consejo para deshacer la preparación del archivo CONTRIBUTING.md:

    $ git reset HEAD CONTRIBUTING.md
    Unstaged changes after reset:
    M	CONTRIBUTING.md
    $ git status
    On branch master
    Changes to be committed:
      (use "git reset HEAD <file>..." to unstage)
    
        renamed:    README.md -> README
    
    Changes not staged for commit:
      (use "git add <file>..." to update what will be committed)
      (use "git checkout -- <file>..." to discard changes in working directory)
    
        modified:   CONTRIBUTING.md

El comando es un poco raro, pero funciona.
El archivo CONTRIBUTING.md esta modificado y, nuevamente, no preparado.

Nota

git reset puede ser un comando peligroso, especialmente si lo llamas con la opción --hard. Sin embargo, en el escenario descrito anteriormente, el archivo que está en tu directorio de trabajo no se toca, por lo que es relativamente seguro.

Por ahora lo único que necesitas saber sobre el comando git reset es esta invocación mágica. Entraremos en mucho más detalle sobre qué hace reset y cómo dominarlo para que haga cosas realmente interesantes en Reiniciar Desmitificado.

Deshacer un Archivo Modificado

¿Qué tal si te das cuenta que no quieres mantener los cambios del archivo CONTRIBUTING.md?
¿Cómo puedes restaurarlo fácilmente - volver al estado en el que estaba en la última confirmación (o cuando estaba recién clonado, o como sea que haya llegado a tu directorio de trabajo)?
Afortunadamente, git status también te dice cómo hacerlo.
En la salida anterior, el área no preparada lucía así:

    Changes not staged for commit:
      (use "git add <file>..." to update what will be committed)
      (use "git checkout -- <file>..." to discard changes in working directory)
    
        modified:   CONTRIBUTING.md

Allí se te indica explícitamente como descartar los cambios que has hecho.
Hagamos lo que nos dice:

    $ git checkout -- CONTRIBUTING.md
    $ git status
    On branch master
    Changes to be committed:
      (use "git reset HEAD <file>..." to unstage)
    
        renamed:    README.md -> README

Ahora puedes ver que los cambios se han revertido.

Importante

Es importante entender que git checkout -- [archivo] es un comando peligroso. Cualquier cambio que le hayas hecho a ese archivo desaparecerá - acabas de sobreescribirlo con otro archivo.
Nunca utilices este comando a menos que estés absolutamente seguro de que ya no quieres el archivo.

Para mantener los cambios que has hecho y a la vez deshacerte del archivo temporalmente, hablaremos sobre cómo esconder archivos (stashing, en inglés) y sobre ramas en [ch03-git-branching]; normalmente, estas son las mejores maneras de hacerlo.

Recuerda, todo lo que esté confirmado en Git puede recuperarse.
Incluso commits que estuvieron en ramas que han sido eliminadas o commits que fueron sobreescritos con --amend pueden recuperarse (véase Recuperación de datos para recuperación de datos).
Sin embargo, es posible que no vuelvas a ver jamás cualquier cosa que pierdas y que nunca haya sido confirmada.

```

### Versión A

```text

Cómo agregar un archivo olvidado al último commit

Agrega el archivo con git add y repite el commit con la opción --amend. El commit nuevo reemplaza al anterior, así que terminas con uno solo.


Los pasos

1. Agrega el archivo que olvidaste. En lugar de forgotten_file va su nombre.

    $ git add forgotten_file

2. Repite el commit. Si quieres revisar o corregir el mensaje, usa este comando.

    $ git commit --amend

   Se abre el editor de mensajes de commit, el mismo que aparece cuando ejecutas git commit sin -m. Ya trae el mensaje de tu commit anterior. Déjalo como está o corrígelo, guarda y cierra el editor.

   Si no quieres tocar el mensaje, usa este otro comando, que no abre el editor.

    $ git commit --amend --no-edit

3. Comprueba el resultado con git show --stat. Muestra el último commit con la lista de sus archivos, y el que olvidaste tiene que figurar.


Por qué funciona

git commit --amend rehace el último commit con lo que haya en ese momento en el área de preparación, que es donde git add deja los cambios. Por eso el archivo se agrega primero. Si no hubieras agregado nada nuevo, el contenido del commit quedaría igual y solo cambiaría el mensaje. La misma opción sirve entonces para corregir un mensaje mal escrito.


Si algo sale mal

El commit que --amend sobrescribe se puede recuperar, como todo lo que alguna vez estuvo en un commit. Pro Git lo explica en la sección «Recuperación de datos». En cambio, lo que pierdas sin haberlo puesto nunca en un commit puede que no vuelvas a verlo.


Si ya subiste el commit con git push

El texto original no trata este caso. El commit corregido es un commit distinto del que subiste, y Git va a rechazar tu próximo git push. Antes de forzar la subida, consulta con quien comparta el repositorio contigo.


Fuente. Pro Git en español, sección 2.4, «Deshacer Cosas». Esa sección llama confirmación al commit. Explica además cómo sacar un archivo del área de preparación y cómo descartar los cambios de un archivo, que no hacen falta para este arreglo.

```

### Versión B

```text

Agregar un archivo olvidado al último commit

Prepara el archivo con git add y repite el commit con la opción --amend.

    $ git add archivo_olvidado
    $ git commit --amend

Cambia archivo_olvidado por el nombre de tu archivo. Al terminar tienes un solo commit. El nuevo, que ya incluye el archivo, reemplaza al anterior.

La documentación en español llama confirmación al commit y área de preparación al lugar donde git add deja los cambios.


Qué pasa al ejecutar git commit --amend

Git abre el mismo editor de siempre, con el mensaje del commit anterior ya escrito. Si el mensaje está bien, guarda y cierra sin tocarlo. Si quieres corregirlo, edítalo antes de guardar.

Al cerrar el editor, Git rehace el último commit con todo lo que haya en el área de preparación.

Si un día solo te equivocas en el mensaje, ejecuta git commit --amend sin preparar nada antes. El contenido del commit queda igual y solo cambia el mensaje.


Si quieres comprobar antes qué va a entrar

--amend incluye todo lo que esté preparado, no solo el archivo olvidado. Después del git add y antes del --amend, mira la lista que aparece bajo "Changes to be committed".

    $ git status

Si en esa lista hay un archivo que no quieres en el commit, sácalo del área de preparación.

    $ git reset HEAD nombre_del_archivo

Este comando solo deshace la preparación. El archivo queda en tu carpeta tal como estaba, con sus cambios. Escríbelo así, sin añadir la opción --hard, que es peligrosa.


Si algo sale mal

Lo que ya está en un commit se puede recuperar, también un commit reemplazado con --amend. Pro Git lo explica en la sección Recuperación de datos. Lo que nunca llegó a un commit puede perderse para siempre.

Esta sección de Pro Git no trata el caso de un commit que ya subiste con git push. Si ya lo subiste, pregunta antes de enmendar.


Fuente

Pro Git en español (git-scm.com), sección 2.4, Fundamentos de Git, Deshacer cosas.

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

## Caso `es_informe`

**Lector.** el consejo de dirección de un liceo público de Montevideo, que tiene que decidir qué hacer con la sala de informática. No son técnicos.

### Material de partida (notas)

```text

Notas para un informe al consejo de dirección sobre la sala de informática
- la sala tiene 24 computadoras de escritorio de 2015. 9 no encienden y no tienen arreglo (placa madre). las otras 15 tardan unos 6 minutos en arrancar y no aceptan la versión actual del navegador
- en cada clase de informática hay entre 28 y 32 alumnos. hoy trabajan de a 2 por máquina y algunos de a 3
- opción A, reparar las 15 que andan. disco SSD y más memoria, $ 4.200 por máquina. quedan rápidas y con el navegador actual. se hace en 2 semanas
- opción B, 30 notebooks nuevas del plan del Ministerio. no le cuestan nada al liceo, pero llegan recién en julio del año que viene, y hace falta un armario con cargadores que cuesta $ 38.000
- opción C, comprar 16 computadoras reacondicionadas a $ 9.500 cada una. se entregan en 3 semanas, con garantía de 1 año
- la comisión de fomento tiene $ 120.000 disponibles para este año
- el profesor de informática recomienda A ahora y pedir B para julio

```

### Versión A

```text

INFORME PARA EL CONSEJO DE DIRECCIÓN
Qué hacer con las computadoras de la sala de informática

RESUMEN

De las 24 computadoras de la sala funcionan 15, y funcionan mal. Las clases tienen entre 28 y 32 alumnos. El consejo tiene que elegir entre tres caminos, que son reparar esas 15, pedir las notebooks del plan del Ministerio o comprar computadoras reacondicionadas.

El profesor de informática recomienda reparar las 15 ahora y pedir las notebooks del Ministerio, que llegarían en julio del año que viene. Las dos cosas juntas le cuestan al liceo $ 101.000. La comisión de fomento tiene $ 120.000 disponibles para este año.

CÓMO ESTÁ LA SALA HOY

La sala tiene 24 computadoras de escritorio de 2015.

- 9 no encienden. Tienen dañada la placa madre, que es la pieza principal, y no tienen arreglo.
- 15 encienden, pero tardan unos 6 minutos en arrancar y no admiten la versión actual del navegador, el programa con el que se entra a internet.

En cada clase de informática hay entre 28 y 32 alumnos. Hoy trabajan de a dos por máquina y algunos de a tres.

LAS TRES OPCIONES

Opción A. Reparar las 15 computadoras que encienden

A cada una se le cambia el disco por uno más rápido, de tipo SSD, y se le agrega memoria. Quedan rápidas y con el navegador actual.

- Costo. $ 4.200 por máquina, $ 63.000 en total.
- Plazo. 2 semanas.
- Qué no resuelve. Siguen siendo 15 máquinas. Los alumnos seguirían trabajando de a dos, y en los grupos de más de 30 algunos de a tres.

Opción B. Recibir 30 notebooks nuevas del plan del Ministerio

Las notebooks no le cuestan nada al liceo. Lo que el liceo tiene que comprar es un armario con cargadores.

- Costo. $ 38.000, el precio del armario.
- Plazo. Llegan recién en julio del año que viene.
- Qué no resuelve. Hasta julio la sala seguiría como está hoy. Después, en los grupos de 31 o 32 alumnos faltarían una o dos notebooks.

Opción C. Comprar 16 computadoras reacondicionadas

Son equipos usados que se revisan y se venden con garantía. En este caso la garantía es de 1 año.

- Costo. $ 9.500 cada una, $ 152.000 en total.
- Plazo. 3 semanas.
- Qué no resuelve. Cuesta $ 32.000 más de lo que tiene la comisión de fomento. Con 16 máquinas todos los grupos trabajarían de a dos, pero ninguno con una máquina por alumno.

LA RECOMENDACIÓN DEL PROFESOR DE INFORMÁTICA

El profesor recomienda hacer la opción A ahora y pedir la opción B para julio.

Los números de arriba muestran lo siguiente.

- La sala queda rápida en 2 semanas, con el gasto más bajo de las tres opciones.
- Desde julio el liceo tendría 30 notebooks y 15 computadoras reparadas. Son 45 equipos, que alcanzan para una máquina por alumno también en los grupos de 32.
- A y B juntas cuestan $ 63.000 más $ 38.000, es decir $ 101.000. Si las dos se pagan con el dinero de este año, a la comisión de fomento le quedan $ 19.000.
- La opción C cuesta más del doble que la A, no entra en el dinero disponible y deja a los alumnos trabajando de a dos, igual que la A.

QUÉ TIENE QUE DECIDIR EL CONSEJO

1. Si aprueba reparar las 15 computadoras por $ 63.000.
2. Si pide las 30 notebooks al Ministerio y aprueba la compra del armario con cargadores por $ 38.000.

```

### Versión B

```text

Qué hacer con la sala de informática

Informe para el consejo de dirección

De las 24 computadoras de la sala de informática hoy funcionan 15, y son lentas. Hay tres opciones para mejorar la sala, que este informe llama A, B y C. El profesor de informática recomienda reparar ahora las 15 computadoras que funcionan (opción A) y pedir las 30 notebooks nuevas del plan del Ministerio, que llegarían en julio del año que viene (opción B). Las dos juntas cuestan $ 101.000, y la comisión de fomento tiene $ 120.000 disponibles para este año.


Cómo está la sala hoy

La sala tiene 24 computadoras de escritorio de 2015. De ellas, 9 no encienden y no tienen arreglo, porque se les dañó la placa madre, que es la pieza principal. Las otras 15 funcionan, pero tardan unos 6 minutos en arrancar y no aceptan la versión actual del navegador, que es el programa con que se entra a internet. Con un navegador viejo, algunas páginas dejan de funcionar.

A cada clase de informática van entre 28 y 32 alumnos. Hoy trabajan de a 2 por máquina, y algunos de a 3.


Las tres opciones

Opción                           Costo       Plazo                     Máquinas   Alumnos por máquina
A. Reparar las 15 que funcionan  $ 63.000    2 semanas                 15         2, y algunos 3
B. 30 notebooks del Ministerio   $ 38.000    julio del año que viene   30         1, y algunos 2
C. 16 reacondicionadas (usadas)  $ 152.000   3 semanas                 16         2

La última columna dice cómo trabajaría una clase de 28 a 32 alumnos con las máquinas que deja cada opción.

Opción A. Reparar las 15 computadoras que funcionan

A cada una se le pone un disco SSD, que es un tipo de disco más rápido, y más memoria. Cuesta $ 4.200 por computadora. Quedan rápidas y aceptan el navegador actual. Siguen siendo 15, así que los alumnos seguirían trabajando de a 2, y algunos de a 3.

Opción B. Recibir 30 notebooks nuevas del plan del Ministerio

Las notebooks no le cuestan nada al liceo. Los $ 38.000 son para un armario con cargadores, que hace falta para tenerlas. Llegan recién en julio del año que viene, y hasta entonces esta opción no cambia nada en la sala. Con 30 notebooks, en una clase de hasta 30 alumnos cada uno trabaja con la suya. En una clase de 31 o 32 alumnos, 1 o 2 parejas comparten.

Opción C. Comprar 16 computadoras reacondicionadas

Reacondicionadas quiere decir usadas y puestas en condiciones para volver a venderlas. Cuestan $ 9.500 cada una y tienen garantía de 1 año. Con 16 computadoras, los alumnos trabajan de a 2 y ninguno de a 3.


Para qué alcanzan los $ 120.000

Qué se hace    Costo        Con los $ 120.000
A sola         $ 63.000     Alcanza y sobran $ 57.000
B sola         $ 38.000     Alcanza y sobran $ 82.000
A y B          $ 101.000    Alcanza y sobran $ 19.000
C sola         $ 152.000    No alcanza, faltan $ 32.000

La opción C no alcanza sola ni combinada con otra.


Cómo quedaría la sala con las opciones A y B, que recomienda el profesor

En 2 semanas las 15 computadoras quedan rápidas y con el navegador actual. Hasta julio del año que viene los alumnos siguen trabajando de a 2, y algunos de a 3. Desde julio, con las 30 notebooks y las 15 computadoras reparadas, habría 45 máquinas, una por alumno aun en una clase de 32.


Lo que falta confirmar antes de decidir

Este informe no tiene tres datos que el consejo puede necesitar.

1. Hasta qué fecha se pueden pedir las notebooks al Ministerio.
2. Cuándo hay que pagar el armario. Los $ 120.000 están disponibles para este año y las notebooks llegan el año que viene.
3. Si la reparación de la opción A tiene garantía, y cuántos años más de uso da en computadoras de 2015.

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
