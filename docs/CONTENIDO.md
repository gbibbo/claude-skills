# Contenido fijo del artículo

Esto es el contenido del artículo, en notas. Es fijo. No se agregan ni se quitan resultados, cifras ni citas, y los números de la tabla y los datos de la figura no cambian. Los rótulos de la tabla y del eje de la figura pueden cambiar si cambian los nombres de las partes o de los grupos (`tools/figura_grupos.py` regenera la figura con `python -I tools/figura_grupos.py tools/salida/partes.csv paper/figs`, y hay que renombrar la salida). Todo lo demás es de quien escribe, la historia, el orden, los nombres de las partes, el título, la prosa y las leyendas. Las notas están en castellano a propósito, para que no haya oraciones en inglés que copiar.

## Lugar y formato

- ICASSP 2027, conferencia principal. Cuatro páginas de cuerpo con figuras y tablas, y una quinta solo para referencias. Doble ciego.
- El resumen lo limita la plantilla por altura. Unas 170 palabras como mucho.
- `paper/spconf.sty` e `IEEEbib.bst` son los del kit oficial de ICASSP. `paper/tabla.tex` tiene el cuerpo de la tabla y `paper/figs/grupos.pdf` la figura.

## De qué trata

- Un benchmark público evaluó ocho detectores de voz listos para usar, sin reentrenarlos, sobre grabaciones de una casa. El benchmark es de los mismos autores y ya está publicado. En doble ciego se lo cita en tercera persona con `\todo{cita del benchmark}`, y el enlace al código queda como `\todo{enlace anónimo}`.
- Los detectores son dos detectores de actividad de voz, WebRTC VAD y Silero VAD, dos reconocedores de habla, Whisper tiny y Whisper small (39 M y 244 M parámetros), y cuatro etiquetadores de sonido entrenados en AudioSet. Estos son PANNs en su variante CNN14 con salidas por cuadro (81 M), E-PANNs, una CNN14 podada con una sola salida por fragmento (24 M), y AST y PaSST (87 M cada uno), también con salida por fragmento.
- Los datos son CHiME-Home, grabado en el living de una familia de dos adultos y dos niños, con un televisor. Son 1946 fragmentos de 4 s a 16 kHz, en los que al menos dos de tres anotadores coincidieron en todas las etiquetas. Vienen de siete sesiones de grabación, divididas en 58 segmentos continuos.
- El corpus anota por separado la voz de las personas presentes (niños, hombre adulto, mujer adulta) y la fuente «video game or TV». Eso permite dos definiciones de qué cuenta como voz. Con la voz en vivo sola hay 1314 positivos (67,5 %). Si la TV también cuenta, hay 1839 positivos (94,5 %). Los fragmentos quedan en tres grupos, 1314 con voz en vivo (con o sin TV), 525 con TV y sin voz en vivo, y 107 sin ninguna de las dos, que pueden tener otros sonidos de la casa.
- Algunas aplicaciones tienen que ignorar la voz de la TV y otras no. Los trabajos citados dan ejemplos, como los sistemas que responden a órdenes y no deben tomar el audio de la TV como una orden. La aplicación concreta que motiva el estudio está sin definir (pregunta abierta a Gabriel), así que no se inventa.
- El benchmark guardó la decisión de cada detector en cada fragmento para 21 umbrales, de 0 a 1 cada 0,05. Informó el AUROC y el F1 en el umbral que maximiza el F1, con cada una de las dos definiciones.
- Con las dos definiciones, ningún detector supera por más de 0,055 el F1 del clasificador que responde voz en todos los fragmentos. Ese F1 sale solo de la proporción de positivos (con 67,5 % de positivos es 0,806 y con 94,5 % es 0,972, una cuenta que se puede usar o no).
- La pregunta del artículo es por qué fallan los detectores. Hay tres fuentes posibles de error, y cada una pide un remedio distinto. Si los puntajes no separan la voz de los otros sonidos, hace falta otro detector o datos del dominio. Si la separan pero el umbral no corresponde a la distribución de los puntajes, alcanza con elegir otro umbral. Si responden a la voz de la TV que la etiqueta cuenta como negativa, hace falta información sobre la fuente de la voz.
- La anotación separada permite aislar las tres. Entre los fragmentos con voz en vivo y los de fondo la etiqueta es la misma con las dos definiciones, así que el AUROC entre ellos mide la separación sin depender de la definición. Las dos definiciones difieren solo en los 525 fragmentos con TV y sin voz en vivo.

## Cómo se midió

- Para la primera fuente, el AUROC entre fragmentos con voz en vivo y fragmentos de fondo.
- Para la segunda, la exactitud balanceada (BA) en tres umbrales. El umbral por defecto de 0,5, que la documentación de Silero VAD recomienda y que se adopta también para los etiquetadores. El umbral oráculo, que maximiza la BA en los mismos fragmentos, que ningún sistema desplegado conoce y que sirve de techo. Y un umbral validado entre sesiones, que para los fragmentos de cada sesión es el que maximiza la BA en las otras seis. Se usa BA en lugar de F1 porque el clasificador que siempre responde voz obtiene 50 % de BA con las dos definiciones.
- Para la tercera, el AUROC entre grupos y la tasa de positivos, el porcentaje de fragmentos clasificados como voz en cada grupo.
- Salvo que se diga otra cosa, BA, umbral oráculo y falsas alarmas se refieren a la definición de solo voz en vivo.
- Los fragmentos de una misma grabación continua están correlacionados. Los intervalos de confianza del 95 % salen de un bootstrap por conglomerados con 2000 remuestreos de los 58 segmentos, y en cada remuestreo se vuelven a elegir los umbrales oráculo y validado.
- Los grupos, el umbral validado entre sesiones y el bootstrap son de este trabajo, definidos después de conocer los resultados agregados del benchmark. El análisis es exploratorio.
- El puntaje de voz de un etiquetador es su máxima probabilidad entre las diez clases de voz y canto de AudioSet. Los puntajes y decisiones por cuadro se agregan por máximo en el fragmento, así que un fragmento es voz si alguno de sus cuadros lo es.
- El AUROC es el área trapezoidal bajo la curva ROC que pasa por los puntos de operación de los 21 umbrales.
- Silero VAD y los cuatro etiquetadores dan puntajes continuos. WebRTC VAD y los dos Whisper dan solo decisiones, así que cada uno tiene un único punto de operación, y en él su AUROC entre dos grupos es igual a su BA entre ellos.
- WebRTC VAD es una prueba de razón de verosimilitudes sobre mezclas gaussianas de voz y ruido en seis bandas, en su modo más agresivo, con una decisión cada 10 ms. Silero VAD es una red de unos 2 MB con una probabilidad de voz cada 32 ms. En Whisper, todo cuadro dentro de una región que Whisper transcribe cuenta como voz.
- Dos transformaciones del pipeline del benchmark cambian la escala de los puntajes, y se conservan porque solo están las decisiones guardadas. A Silero VAD le aplica una función logística a una salida que ya es probabilidad, lo que lleva [0, 1] a [0,50, 0,73]. Es monótona y conserva el orden de los fragmentos, pero deja todos los puntajes en o por encima del umbral por defecto y solo cuatro de los 21 umbrales (0,55 a 0,70) dentro del rango. A AST le normaliza los 527 logits con softmax, aunque AST se entrenó con una sigmoide independiente por clase. Las clases que coinciden compiten por la probabilidad, lo que baja el puntaje de voz cuando hay varias activas y puede cambiar el orden. Los resultados de estos dos detectores los describen tal como corren en este pipeline, no tal como se publicaron.

## Qué se encontró

### Primera fuente, la separación entre voz en vivo y fondo

- Los cuatro etiquetadores separan los dos grupos, con AUROC desde 0,934 (E-PANNs) hasta 0,985 [0,976, 0,992] (PaSST). En su umbral oráculo detectan entre 83 y 90 % de los fragmentos con voz en vivo con a lo sumo 3 % de falsas alarmas en los de fondo.
- Silero VAD llega a 0,801 [0,746, 0,849]. Probablemente subestima su separación, porque el pipeline deja solo cuatro umbrales dentro de su rango, y un área trapezoidal con tan pocos puntos queda por debajo de una curva ROC cóncava.
- Los detectores que solo dan decisiones llegan a entre 0,628 y 0,773, y fallan de maneras distintas. WebRTC VAD tiene 42 % de falsas alarmas en los fragmentos de fondo. Como un fragmento es voz si lo es alguno de sus 400 cuadros, una tasa de 0,14 % por cuadro produciría esa tasa con cuadros independientes, y una regla que pida varios cuadros de voz probablemente la bajaría. Los dos Whisper pierden 43 % de los fragmentos con voz en vivo. La conjetura es que tienen voz corta, lejana o de niños que Whisper no transcribe, y escucharlos lo probaría. Whisper small tiene además 19 % de falsas alarmas en el fondo, contra 3 % de Whisper tiny, posiblemente por texto alucinado.
- Conclusión de esta parte. Los puntajes de los etiquetadores tienen información para separar la voz en vivo, así que la falta de separación explica poco de sus errores. Los detectores que solo dan decisiones separan mal y no tienen umbral que ajustar, así que su remedio es otro detector u otra regla de agregación.

### Segunda fuente, el umbral

- PANNs pierde menos de un punto de BA en 0,5 (71,1 contra 71,9 %) y PaSST 4,8 puntos. E-PANNs pierde 19,2 puntos y AST 18,0 (56,9 contra 74,9 %), porque en 0,5 su tasa de aciertos cae a 36 y 39 %. Silero VAD pierde 12,0 puntos, porque en 0,5 clasifica todo como voz y queda en 50,0 %.
- Las causas son distintas. En Silero VAD y AST, la pérdida sale de las transformaciones del pipeline. Ningún puntaje de Silero VAD llega a 0,75, como predice el mapa a [0,50, 0,73], y el umbral oráculo de AST baja a 0,15, coherente con una softmax que reparte probabilidad entre clases simultáneas. E-PANNs no sufre ninguna transformación, pero su umbral oráculo es 0,05, el más bajo por encima de cero, contra 0,80 de PANNs, que agrega por máximo sus puntajes por cuadro. La conjetura es que la única salida por fragmento de E-PANNs da puntajes bajos a fragmentos con voz breve, y puntajes por cuadro lo probarían.
- El umbral validado entre sesiones recupera la pérdida sin etiquetas de la sesión evaluada. Lleva AST a 74,4 % y E-PANNs a 74,3 %, ganancias sobre el umbral por defecto de 17,5 [12,1, 23,0] y 19,2 [14,8, 22,9] puntos, a menos de medio punto del oráculo. En Silero VAD la ganancia es 12,0 puntos, con un intervalo [−3,8, 20,0] que incluye el cero, porque solo cuatro umbrales caen en su rango.
- Aun en el umbral oráculo, los etiquetadores llegan solo a 72 a 75 % de BA con la definición de voz en vivo, contra 87 a 91 % si la TV cuenta como voz. Las dos definiciones difieren solo en los 525 fragmentos con TV y sin voz en vivo, así que la diferencia nace ahí.

### Tercera fuente, la voz de la TV

- En su umbral oráculo, los etiquetadores dan falsas alarmas en 46 a 48 % de los fragmentos con TV y sin voz en vivo, y esos fragmentos son entre 99 y 100 % de todas sus falsas alarmas. Su AUROC entre fragmentos con TV y fragmentos de fondo, de 0,71 a 0,85, muestra que el audio de la TV sube sus puntajes de voz.
- El AUROC entre fragmentos con voz en vivo y fragmentos con TV es de 0,64 a 0,71 en los etiquetadores, el más alto PaSST con 0,706 [0,578, 0,813], y de 0,58 a 0,61 en los demás. Ningún umbral puede detectar la mayor parte de la voz en vivo sin dar muchas falsas alarmas en la TV. Separar la voz en vivo de la de la TV pide información sobre la fuente de la voz, que un detector de sonido de medios como el de Papayiannis et al. podría dar y que estos puntajes codifican poco.
- Todo detector clasifica como voz entre 35 y 50 % de los fragmentos con TV, una tasa entre la que tiene en los fragmentos con voz en vivo y la que tiene en los de fondo (la figura).
- Si la TV cuenta como voz, aun en su umbral oráculo los etiquetadores pierden 34 a 54 % de los fragmentos con TV. La conjetura es que esos fragmentos tienen audio de TV sin voz, como música o efectos de un juego, porque la anotación marca una fuente y no la voz. Anotar la voz en esos fragmentos lo probaría. Si la conjetura es cierta, los errores con las dos definiciones salen de puntajes que responden a la voz de cualquier fuente. Una definición cuenta como falsas alarmas las respuestas a la voz de la TV, y la otra cuenta como pérdidas los fragmentos de TV sin voz.

## Qué se recomienda y qué límites tiene

- Antes de comparar detectores, calcular el AUROC entre fragmentos cuya etiqueta no depende de la definición, porque solo un valor bajo ahí muestra que los puntajes no tienen información sobre la voz.
- Antes de atribuir las falsas alarmas a una mala separación, contar las que caen en fragmentos cuya etiqueta depende de la definición, como los de TV, porque esas piden información sobre la fuente y no un detector mejor.
- Elegir el umbral en otras sesiones de la misma casa en lugar de usar el umbral por defecto.
- Límites. Una sola casa, siete sesiones y 107 fragmentos de fondo, lo que ensancha los intervalos de la primera parte. El umbral validado sale de la misma casa, así que no se probó entre casas. Solo hay decisiones en 21 umbrales, así que el AUROC es aproximado. Las etiquetas son débiles, una por fragmento de 4 s, así que un fragmento con una palabra breve cuenta igual que uno con voz continua.

## Trabajo previo que el artículo usa (las citas están en `paper/refs.bib`)

- PANNs (kong2020panns, y kong2020zenodo para los pesos con salida por cuadro), E-PANNs (singh2023epanns), AST (gong2021ast) y PaSST (koutini2022passt) se entrenan con las clases de voz junto con las demás clases de AudioSet (gemmeke2017audioset), y sus autores los evaluaron con la precisión media sobre todas las clases, que no aísla la voz.
- Dinkel et al. (dinkel2021vad) entrenaron un VAD con las etiquetas por fragmento de AudioSet, con un etiquetador como maestro, y lo evaluaron en grabaciones reales.
- Koenecke et al. (koenecke2024careless) encontraron texto alucinado en cerca del 1 % de las transcripciones de Whisper (radford2023whisper), más seguido en hablantes con pausas largas, lo que sobre audio sin voz daría falsas alarmas en un detector basado en Whisper.
- Saerens et al. (saerens2002adjusting) corrigieron las probabilidades de un clasificador cuando cambian las proporciones de clases, reestimándolas sin etiquetas. Este trabajo, en cambio, elige el umbral en las otras sesiones de la misma casa, lo que pide etiquetas del dominio pero ningún modelo de las proporciones.
- La documentación de Silero VAD (silero2024vad) recomienda 0,5.
- Lipton et al. (lipton2014optimal) probaron que un clasificador sin información maximiza el F1 etiquetando todo como positivo. Con muchos positivos, elegir el umbral por F1 puede reducir un detector al clasificador que siempre responde voz.
- Ding et al. (ding2020personalvad) condicionaron un VAD en el embedding de un hablante inscripto, motivados por el audio de TV que dispara falsamente a los reconocedores.
- Mallidi et al. (mallidi2018device) distinguieron enunciados dirigidos al dispositivo de la voz de fondo, que en un living incluye la de la TV.
- Papayiannis et al. (papayiannis2018media) detectaron sonido de medios, como una TV encendida, con F1 de 0,71 sobre 311 h de grabaciones de casas, para que el audio de medios no se tome como una orden del usuario.
- WebRTC VAD (wiseman_pywebrtcvad) y CHiME-Home (foster2015chimehome).
- Ninguno de estos trabajos evalúa detectores listos para usar sobre fragmentos anotados por separado para voz en vivo y TV, y el benchmark que lo hizo informó, para cada definición, cifras que mezclan la separación con la respuesta a la voz de la TV.
