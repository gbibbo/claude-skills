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

### Versión B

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

### Versión B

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

### Versión B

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

## Case `en_legal`

**Reader.** the author of a small personal blog who wants to use a photo published under CC BY 4.0, slightly cropped, and needs to know exactly what credit to give and where to put it. Not a lawyer.

### Source material (original text)

```text

Section 3 -- License Conditions.

Your exercise of the Licensed Rights is expressly made subject to the
following conditions.

  a. Attribution.

       1. If You Share the Licensed Material (including in modified
          form), You must:

            a. retain the following if it is supplied by the Licensor
               with the Licensed Material:

                 i. identification of the creator(s) of the Licensed
                    Material and any others designated to receive
                    attribution, in any reasonable manner requested by
                    the Licensor (including by pseudonym if
                    designated);

                ii. a copyright notice;

               iii. a notice that refers to this Public License;

                iv. a notice that refers to the disclaimer of
                    warranties;

                 v. a URI or hyperlink to the Licensed Material to the
                    extent reasonably practicable;

            b. indicate if You modified the Licensed Material and
               retain an indication of any previous modifications; and

            c. indicate the Licensed Material is licensed under this
               Public License, and include the text of, or the URI or
               hyperlink to, this Public License.

       2. You may satisfy the conditions in Section 3(a)(1) in any
          reasonable manner based on the medium, means, and context in
          which You Share the Licensed Material. For example, it may be
          reasonable to satisfy the conditions by providing a URI or
          hyperlink to a resource that includes the required
          information.

       3. If requested by the Licensor, You must remove any of the
          information required by Section 3(a)(1)(A) to the extent
          reasonably practicable.

       4. If You Share Adapted Material You produce, the Adapter's
          License You apply must not prevent recipients of the Adapted
          Material from complying with this Public License.

```

### Version A

```text

How to credit a cropped CC BY 4.0 photo on your blog

Put a credit line like this one directly under the photo.

    Photo by Maria Silva, cropped. Licensed under CC BY 4.0.

Use the photographer's name in place of the example name. Link the word "Photo" to the page where you found the photo. Link "CC BY 4.0" to https://creativecommons.org/licenses/by/4.0/.

That line covers what section 3(a) of the licence asks of anyone who shares the photo, changed or not. The rest of this note explains each part, so you can adapt the line to your case.


What the credit must contain

Two things are always required.

1. A statement that you changed the photo. You cropped it, so say so. One word, "cropped", is enough. If the page where you found the photo says that someone had already modified it, keep that note too.

2. The licence. Say that the photo is licensed under CC BY 4.0, and either link to the licence or include its text. On a blog the link is the practical choice.

Five more things are required only if the photographer supplied them with the photo. If they did, you must keep them.

3. The name of the creator, written the way the photographer asks, as long as the request is reasonable. This may be a pseudonym. If the photographer names anyone else who should be credited, credit them too.

4. A copyright notice, for example a line that starts with the © sign.

5. A notice that refers to the licence.

6. A notice that refers to the disclaimer of warranties.

7. A link to the photo, as far as that is reasonably practicable. On a blog it is.

If the photo came without one of these, for example with no copyright notice, you have nothing to keep for that item.


Where to put it

The licence does not name a place. It says you may meet these conditions "in any reasonable manner based on the medium, means, and context" in which you share the photo. A caption directly under the photo is a safe choice on a blog, because the reader sees the credit together with the photo.

The licence gives one example of what may be reasonable, which is a link to a page that includes the required information. So if the photo's original page shows the copyright notice, the licence notice and the disclaimer notice, the link in your credit line may be enough, and you would not need to copy them into your post.


Two obligations that may come up later

If the photographer asks you to remove any of the information in items 3 to 7, such as their name, you must remove it as far as reasonably practicable.

If you put a licence of your own on your cropped version, that licence must not prevent the people who receive it from complying with CC BY 4.0.

```

### Version B

```text

How to credit a cropped CC BY 4.0 photo on your blog

If the page where you found the photo names the creator and the license and nothing more, a caption like this one directly under the photo is enough.

    Photo by Ana Pérez, cropped. Licensed under CC BY 4.0.

Put the creator's name in place of "Ana Pérez". Make "Photo" a link to the original photo and "CC BY 4.0" a link to https://creativecommons.org/licenses/by/4.0/.

If the page gives more, such as a copyright notice, your credit must keep that too.


What the credit must contain

The requirements come from section 3(a) of the license. They are conditions, so your permission to use the photo depends on meeting them.

Two things are required in every case.

1. Say that the photo is licensed under CC BY 4.0, and link to the license. You may include the full text of the license in place of the link.
2. Say that you modified the photo. The word "cropped" does this. If the photo came with a note about earlier changes made by someone else, keep that note.

Five more things are required only if the licensor supplied them with the photo. The licensor is the person or organization that offers the photo under the license, often the photographer. Look at the page where you found the photo and keep each of these that appears there.

- The name of the creator, and of anyone else the licensor designated to receive credit. Give the names in the way the licensor asked, as long as that way is reasonable. If the licensor designated a pseudonym, use the pseudonym.
- A copyright notice, for example "© 2024 Ana Pérez".
- A notice that refers to the CC BY 4.0 license.
- A notice that refers to the disclaimer of warranties. The disclaimer is the part of the license that says the photo comes with no guarantees.
- A web address or link to the original photo. You must keep it as far as that is reasonably practicable.


Where to put the credit

The license names no place. You may meet the requirements above in any reasonable manner, given the medium, the means and the context in which you share the photo. The license gives one example. A link to a page that contains the required information may be a reasonable way to provide it.

On a blog, a caption under the photo is the common choice. A credit line at the end of the post is another.


If the licensor asks you to remove something

The licensor can ask you to remove any of the five items that came with the photo, such as the creator's name. You must then remove it, as far as that is reasonably practicable.


If you put a license of your own on the cropped photo

Section 3 has one more rule. If you share "Adapted Material" that you produced, the license you apply to it must not prevent the people who receive it from complying with CC BY 4.0. Section 3 does not say whether a slightly cropped photo counts as Adapted Material. The license defines that term in its section 1.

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

## Case `en_admin`

**Reader.** a traveller who booked a flight with a U.S. airline. The airline later gave the flight a new number and rebooked them on it, with the same departure time. They want to know whether they can still get a refund as if the flight had been cancelled.

### Source material (original text)

```text

Airline Refunds and Other Consumer Protections

SUMMARY: The U.S. Department of Transportation (Department or DOT) is extending its current enforcement discretion, announced on December 5, 2025, regarding specific refund regulations. Under current regulations, a flight assigned a different flight number than was active at the time of ticket purchase is considered a "cancelled flight," making the consumer eligible for a prompt refund and related notifications. The Department is extending its discretion to not enforce these requirements for renumbered flights, provided that the passenger is rebooked on a flight with a new number and the flight operates without any "significant change or delay" as defined in its regulations. This extension provides the Department with the necessary time to complete the pending rulemaking addressing the definition of a flight cancellation.

```

### Version A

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

### Version B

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

## Case `en_email`

**Reader.** the 140 members of a running club, from beginners to experienced runners, who may enter the club's first 10 km race.

### Source material (notes)

```text

Notes for an email to club members about the club's first 10 km race
- Sunday 14 December, start 9:00 at the main gate of Victoria Park. 10 km, two laps of the park
- entry £12 for members, £18 for non-members (friends welcome). entries close Sunday 7 December at midnight, or earlier if we reach 300 runners
- enter on the club website. members use the code CLUB10 to get the member price
- bib pick-up Saturday 13 December 2 to 5pm at the clubhouse, or on race day 7:45 to 8:30 at the start. no pick-up after 8:30
- the course closes at 10:30. anyone still running then is asked to stop
- we need 25 volunteer marshals, 8:15 to 10:45. volunteers get a free entry to the January 5 km. sign up with Tom at training
- Park Road is closed 8:00 to 11:00. park at the leisure centre car park, free on Sundays
- no refunds unless the race is cancelled. entries can be transferred to another runner until 10 December
- from Dana Okafor, race director

```

### Version A

```text

Subject: Club 10 km race on Sunday 14 December, enter by 7 December

Hi everyone,

The club's first 10 km race is on Sunday 14 December. It starts at 9:00am at the main gate of Victoria Park and covers two laps of the park. To run, enter on the club website by midnight on Sunday 7 December. Entries close sooner if we reach 300 runners.

Time limit

The course closes at 10:30am, an hour and a half after the start. To finish in time you need to average 9 minutes per kilometre or faster, which is about 14 and a half minutes per mile. We will ask anyone still running at 10:30am to stop.

Price and entry

Entry costs £12 for members and £18 for non-members, and friends are welcome. If you are a member, use the code CLUB10 when you enter to get the member price.

We give refunds only if the race is cancelled. If you enter and then cannot run, you can transfer your entry to another runner until Wednesday 10 December.

Race number

Collect your race number, also called your bib, at one of these two times.

- Saturday 13 December, from 2pm to 5pm, at the clubhouse
- Race day, from 7:45am to 8:30am, at the start

We cannot give out race numbers after 8:30am.

Parking

Park Road is closed from 8:00am to 11:00am on race day. Park at the leisure centre car park, which is free on Sundays.

Volunteering

We need 25 volunteer marshals from 8:15am to 10:45am. The shift covers the whole race, so it is for people who are not running. Each volunteer gets a free entry to the January 5 km. To sign up, speak to Tom at training.

Dana Okafor
Race director

```

### Version B

```text

Subject: Enter the club's first 10 km race on Sunday 14 December

Dear members,

The club is holding its first 10 km race on Sunday 14 December, and I hope you will either run it or help us put it on. The race starts at 9:00am at the main gate of Victoria Park and is two laps of the park.

How to enter
Enter on the club website. Entry costs £12 for members and £18 for non-members, and friends are welcome. Type the code CLUB10 when you enter to get the member price.

Entries close at midnight on Sunday 7 December. They will close sooner if we reach 300 runners, so enter early to be sure of a place.

We cannot refund an entry unless the race is cancelled. If you find you cannot run, you can transfer your entry to another runner until 10 December.

Time limit
The course closes at 10:30am, an hour and a half after the start, and anyone still running then will be asked to stop. To finish in time you need to average 9 minutes per kilometre or faster.

Collecting your bib (your race number)
Collect it at one of these two times.
- Saturday 13 December, 2:00pm to 5:00pm, at the clubhouse
- Race day, 7:45am to 8:30am, at the start

We cannot hand out bibs after 8:30am on race day.

Getting there
Park Road will be closed from 8:00am to 11:00am. Park at the leisure centre car park, which is free on Sundays.

If you would rather help than run
We need 25 volunteer marshals from 8:15am to 10:45am. Every volunteer gets a free entry to the club's 5 km race in January. To sign up, speak to Tom at training.

Dana Okafor
Race director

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
