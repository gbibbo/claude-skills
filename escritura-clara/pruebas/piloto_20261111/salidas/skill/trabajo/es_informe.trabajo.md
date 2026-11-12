# es_informe · notas de trabajo

## Ficha

1. Quién lee. La dirección de un instituto de investigación. Sabe que hay un clúster de cómputo y qué es una encuesta y una mediana. No conoce las colas, el planificador ni cómo se reparten las GPU.
2. Para qué lee. Aprobar o no el límite de GPU por usuario antes del 1 de diciembre.
3. Cómo lee. Una carilla, de corrido, con atención. Puede volver a buscar una cifra en una reunión.
4. Idioma, registro y trato. Español, formal y directo. Escribe el equipo técnico como «nosotros» y se nombra a «la dirección».
5. Modo. `redactar`. La fuente de verdad son las notas.

## Inventario de las notas

1. Encuesta abierta del 1 al 15 de septiembre. Contestaron 64 de 110 usuarios con cuenta activa.
2. 41 de 64 dicen que esperan más de 24 horas en la cola de GPU al menos una vez por semana.
3. La espera mediana que reportan es de 9 horas. Entre los de doctorado es de 20 horas (23 respuestas de doctorado).
4. El 70 % del tiempo de GPU lo usan 6 usuarios. Dato del log del planificador, no de la encuesta.
5. 38 de 64 no sabían que existe la cola nocturna de baja prioridad, que casi no tiene espera.
6. 12 personas contestaron que dejaron de usar el clúster y pagan nube con fondos del proyecto. Gasto estimado por ellos mismos, entre 150 y 900 dólares por mes cada uno.
7. Pedidos más repetidos. Límite de GPU por usuario (29 menciones), documentación de las colas (22), más GPU (19).
8. Reserva. Los que contestan son probablemente los más disconformes. La encuesta era voluntaria.
9. Propuesta del equipo técnico. Límite de 2 GPU simultáneas por usuario en horario diurno (8 a 20) durante un trimestre de prueba. Sin límite de noche. Y una página de una carilla que explique las colas.
10. No se propone comprar GPU ahora. Sin el límite no se sabe cuánta demanda real hay.
11. La dirección tiene que aprobar el límite antes del 1 de diciembre para aplicarlo en enero.

Dudas del original.
- (2) y (3) miden cosas distintas (la peor espera de la semana y la espera mediana). Se dan las dos sin mezclarlas.
- (9) y (11). No dice que el trimestre sea de enero a marzo. Dice un trimestre y aplicarlo en enero. Se escribe así.
- (11) Lo que se aprueba es el límite. La página no pide aprobación según las notas.
- Las notas no dicen a cuántos usuarios alcanzaría el límite ni si tiene costo. Un lector que decide lo puede preguntar. Se avisa.

## Lo principal

Pedimos que la dirección apruebe antes del 1 de diciembre un límite de 2 GPU a la vez por usuario, de día, durante un trimestre de prueba desde enero. Seis usuarios ocupan el 70 % del tiempo de GPU y el resto espera.

## Esquema

1. Lo que pedimos. Qué es el límite, cuándo regiría, hasta cuándo hay que aprobarlo. Con una línea que explica GPU y cola.
2. Por qué lo pedimos. Primero el dato del registro, que no depende de la encuesta. Después la encuesta con su reserva, antes de sus cifras. Después las cifras, en lista.
3. Qué más proponemos y qué no. La página de las colas. No comprar GPU ahora, con su razón.

Orden revisado. La reserva sobre la encuesta va antes de las cifras, para que el lector las pese al leerlas y no tenga que volver.
Se agrega la explicación de GPU, cola y planificador. No se saca nada.

## Lecturas

Primera, de a un párrafo.
- P1. «GPU» aparecía en el pedido sin explicar. Se explica en la oración siguiente, con la cola.
- Datos. «log del planificador» no lo tiene este lector (L-02). Queda «registro del planificador, el programa que asigna los turnos».
- Datos. «pagan nube» es jerga. Queda «pagan cómputo en la nube».
- Propuesta. «No proponemos comprar GPU» dejaba al lector sin saber cuándo se sabría. Se agrega que el trimestre de prueba sirve para medir la demanda, marcado como agregado en la entrega.

Segunda, oración por oración. Las oraciones de la lista empezaban con cifra. Se reordenan para que no abran con número (ES-18). «espera» se usa siempre para lo mismo.

## Fidelidad

Control mecánico (`fidelidad.py`, sale con 1).
- Cifra solo en el original. El 6 quedó como «Seis» porque abre la oración (ES-18).
- «sin» del original («sin límite de noche») quedó como «De noche no habría límite».
- Cuantificadores nuevos. «todos» está en la explicación de las GPU. «más de la mitad» titula 38 de 64, que es el 59 %. La primera versión decía «pocos conocen», que exageraba, y se corrigió.
- «permitiría» y «podría» son el agregado sobre el trimestre y la descripción del límite.

Comparación de afirmaciones.
1 a 8. Iguales. La reserva (8) va antes de las cifras de la encuesta.
9. Igual. «2 GPU simultáneas» se explica como «no más de 2 a la vez».
10. Igual, más el agregado «el trimestre de prueba permitiría medirla». Informado.
11. Igual.
Agregados. Explicación de GPU, cola y planificador. Los cuatro rótulos de la lista.

Lectura final de corrido como la dirección. Sin tropiezos. El plazo del 1 de diciembre estaba dos veces en párrafos vecinos y quedó una.
