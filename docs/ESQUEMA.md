# Esquema del cuerpo, una frase por párrafo

Escrito el 4 de noviembre de 2026 antes del primer borrador, desde `docs/CONTENIDO.md`, `docs/GENERO.md` y las salidas de `tools/salida/`. No hay versión anterior. Las cifras se recalcularon con `tools/verificar_cifras.py` (sección «Cifras del cuerpo»). Al final está lo que cambió del esquema en cada pasada.

## La historia en cinco oraciones

Escrita sin mirar nada, en palabras comunes, para probar la idea.

1. **El problema.** En una casa con televisor, los detectores de voz listos para usar no superan claramente al clasificador que responde voz siempre, y esa cifra no dice por qué fallan.
2. **Por qué le importa a un colega.** Hay tres causas posibles y cada una pide otro remedio. Si los puntajes no separan la voz del resto hace falta otro detector o datos del dominio, si el umbral está mal puesto alcanza con elegir otro, y si el detector responde a la voz de la TV hace falta saber de dónde viene la voz.
3. **Qué se hizo.** Se reanalizaron las decisiones guardadas de ocho detectores en un corpus de un living que anota por separado la voz de las personas y la TV, midiendo cada causa en los fragmentos donde actúa.
4. **Qué se encontró.** Los etiquetadores de AudioSet separan bien la voz en vivo del fondo. A dos de ellos el umbral por defecto les cuesta unos 18 puntos, que un umbral elegido en otras sesiones recupera. Casi todas sus falsas alarmas caen en fragmentos con TV, que sus puntajes apenas separan de la voz en vivo. Los VAD y Whisper separan mal la voz en vivo del fondo.
5. **Qué cambia para quien lo lea.** Antes de cambiar de detector hay que medir la separación en fragmentos cuya etiqueta no depende de la definición y contar las falsas alarmas que caen en la TV, porque para los etiquetadores el remedio es un umbral del dominio e información sobre la fuente, no un detector mejor.

**Leída como un colega.** Entiende el problema y le importa si despliega un detector en una casa. La última oración le dice algo que no sabía, que el mejor etiquetador ya separa la voz en vivo con AUROC 0,985 y que su error está en otro lado. La historia sale.

## Lo que dice el artículo

Dos cosas. (1) La cifra agregada de un benchmark doméstico mezcla tres fuentes de error, y la anotación separada de voz en vivo y TV las aísla. (2) En esta casa, los etiquetadores discriminan bien la voz en vivo, su umbral por defecto puede estar mal puesto y se corrige con otras sesiones, y lo que queda es la respuesta a la voz de la TV. Los detectores que solo dan decisiones discriminan mal.

## Partes

Las partes salen del camino de una decisión por fragmento. El detector lleva el fragmento a un puntaje, el umbral lleva el puntaje a una decisión, y la evaluación compara la decisión con una etiqueta que depende de qué fuentes cuentan como voz. El error puede entrar en cada uno de esos tres puntos. La tercera no es una etapa del detector, y el texto no la llama etapa.

| Parte | Mecanismo del que sale | Huella de un error en las medidas | Pregunta | Prueba | Expectativa (exploratoria) | Resultados |
| --- | --- | --- | --- | --- | --- | --- |
| Discrimination | El puntaje | AUROC entre voz en vivo y fondo cerca de 0,5, con cualquier umbral | RQ1 | AUROC voz en vivo contra fondo, que no depende de la definición | Si faltara información, AUROC bajo | 4.1 |
| Decision threshold | El umbral | BA en el umbral por defecto muy debajo de la del oráculo con AUROC alto | RQ2 | BA en el umbral por defecto, el validado entre sesiones y el oráculo | Si el umbral estuviera mal puesto, la brecha se cierra con otro umbral | 4.2 |
| Speech source | La comparación con la etiqueta | Falsas alarmas concentradas en los fragmentos con TV, AUROC bajo entre voz en vivo y TV | RQ3 | Tasa de positivos por grupo, AUROC entre grupos y parte de las falsas alarmas en la TV | Si los puntajes responden a la voz de cualquier fuente, la TV queda entre la voz en vivo y el fondo | 4.3 |

## Espacio

| Sección | Columnas previstas | Columnas reales en el PDF |
| --- | --- | --- |
| Título y resumen | 0,6 | 0,6 |
| Introducción | 1,1 | 1,5 |
| Trabajo relacionado | 0,6 | 0,6 |
| Método | 1,5 | 1,6 |
| Resultados, con tabla y figura | 2,7 | 2,6 |
| Conclusión | 0,7 | 0,6 |

## Cifras del cuerpo

Todas salen de `tools/salida/partes.csv` e `informe_partes.txt` (salida del análisis por grupos, con el bootstrap), salvo las del F1 del clasificador trivial, de `informe_analisis.txt`. `tools/verificar_cifras.py` las recalcula desde `metricas.csv` sin bootstrap y coincide hasta el tercer decimal, salvo el AUROC entre voz en vivo y fondo de AST (0,954 contra 0,956) y de PANNs (0,971 contra 0,972), que quedan como en la tabla fija.

| Cifra | Dónde va | Fuente | Referente |
| --- | --- | --- | --- |
| 1946 fragmentos, 1314, 525 y 107 por grupo, 67,5 y 94,5 % de positivos | Introducción y método | `informe_analisis.txt` | El clasificador trivial |
| F1 del clasificador trivial 0,806 y 0,972, ningún detector lo supera por más de 0,055 | Introducción | `informe_analisis.txt`, `f1max_cmf` de PaSST 0,861 | El clasificador trivial |
| AUROC voz en vivo contra fondo, 0,934 a 0,985 en los etiquetadores, 0,801 Silero, 0,628 a 0,773 los demás | 4.1 y tabla | `auroc_viva_nada` | Azar 0,5 |
| Tasas en el oráculo, 83 a 90 % de aciertos, a lo sumo 3 % de falsas alarmas en el fondo | 4.1 | `tasa_viva_en_umax_cmf`, `tasa_nada_en_umax_cmf` | |
| WebRTC 42 % de falsas alarmas en el fondo, 0,14 % por cuadro con 400 cuadros | 4.1 | `tasa_nada_en_05`, cuenta 1 − (1 − 0,0014)^400 = 0,43 | |
| Whisper pierde 43 %, Whisper small 19 % y tiny 3 % de falsas alarmas en el fondo | 4.1 | `tasa_viva_en_umax_cmf`, `tasa_nada_en_umax_cmf` | |
| BA en 0,5, en el validado y en el oráculo | 4.2 y tabla | `ba05_cmf`, `baloso_cmf`, `bamax_cmf`, `gan_loso_cmf` | Clasificador trivial 50 % |
| Umbrales oráculo 0,05, 0,15, 0,80 | 4.2 | `umax_cmf` | El umbral por defecto 0,5 |
| Oráculo con la TV como voz, 87 a 91 % | 4.2 y tabla | `bamax_cmfv` | La misma BA con solo voz en vivo |
| Falsas alarmas en la TV 46 a 48 %, 99 a 100 % de las falsas alarmas | 4.3 | `tasa_tv_en_umax_cmf`, `informe_analisis.txt` | |
| AUROC TV contra fondo 0,71 a 0,85, voz en vivo contra TV 0,64 a 0,71 y 0,58 a 0,61 | 4.3 y tabla | `auroc_tv_nada`, `auroc_viva_tv` | Azar 0,5 |
| Todo detector, 35 a 50 % de la TV como voz | 4.3 y figura | `tasa_tv_en_umax_cmf` | Sus tasas en voz en vivo y fondo |
| Con la TV como voz, los etiquetadores pierden 34 a 54 % de la TV | 4.3 | `tasa_tv_en_umax_cmfv` | |

## Párrafos

| Lugar | Qué afirma | Qué lo justifica ahí | Bisagra con lo anterior |
| --- | --- | --- | --- |
| Resumen | Escenario, las tres fuentes con remedios distintos, qué se hizo, un hallazgo por parte, qué pide el error que queda | Autocontenido, a lo sumo tres cifras con referente | Abre |
| Intro 1 | La casa es un escenario difícil para la voz por los sonidos y la TV, que según la aplicación cuenta o no como voz, y la detección se hace con modelos sin reentrenar de tres tipos | Citas generales | Abre, desde el escenario y no desde la tarea, para no repetir el resumen |
| Intro 2 | Un benchmark público halló que ninguno supera claramente al clasificador trivial en F1, con las dos definiciones, y la cifra no distingue por qué | La cuenta del F1 trivial y Lipton | Qué pasa cuando se los prueba en una casa |
| Intro 3 | Tres puntos donde entra el error (puntaje, umbral, comparación con la etiqueta), cada uno con su remedio, y sus nombres | El camino de una decisión | «la cifra no distingue» pide saber qué distinguir |
| Intro 4 y RQ | La anotación separada da tres grupos y aísla las tres, se reanalizan las decisiones del benchmark, tres preguntas | Los grupos fuente y fondo tienen la misma etiqueta con las dos definiciones | Cómo se separan las tres |
| Trabajo relacionado | Por parte. Discrimination, etiquetadores evaluados con mAP, Dinkel, Koenecke. Threshold, Silero 0,5, Saerens. Source, Ding, Mallidi, Papayiannis, y lo que ninguno hizo | Cada antecedente con qué hizo y qué sugiere para su pregunta | Por las tres partes en orden |
| Método, abordaje | La huella de cada fuente y la medida que la muestra, BA en lugar de F1, los tres umbrales, la definición por defecto, el bootstrap y lo exploratorio | Cada decisión con la necesidad que la pide | Las preguntas piden medidas |
| Método, datos y detectores | Corpus, grupos, detectores con su salida, cómo se arma el puntaje del fragmento, el AUROC por 21 umbrales, y las dos transformaciones del pipeline | Cada objeto con su glosa | Sobre qué se mide |
| Resultados, entrada | Cómo leer la tabla y la figura | | |
| Resultados, Discrimination (RQ1) | Qué se vería si faltara información, los etiquetadores separan, Silero subestimado, los de solo decisiones separan mal y por qué, respuesta | | Abre resultados |
| Resultados, Decision threshold (RQ2) | Si discriminan, el error está en el umbral o en la TV. Pérdidas en 0,5 y sus causas, lo que recupera el umbral validado, lo que queda en el oráculo nace en la TV, respuesta | | «si discriminan, ¿de dónde sale el error?» |
| Resultados, Speech source (RQ3) | Falsas alarmas en la TV, la TV sube los puntajes, ningún umbral separa voz en vivo de TV, la figura, la definición con TV y su conjetura, respuesta | | «lo que queda nace en los fragmentos con TV» |
| Conclusión | Una respuesta por pregunta, un control por respuesta, límites | | |

**Fuera del cuerpo.** Nada. No hay material suplementario y el contenido es fijo.

## Glosario

| Concepto | Término | Prohibidos en el cuerpo |
| --- | --- | --- |
| La tarea | speech detection | voice detection |
| Detectores usados sin reentrenar | off-the-shelf detectors | pretrained-only |
| Voz de las personas presentes | live speech | real speech, human speech |
| Voz reproducida por el televisor | TV speech | broadcast speech, media speech |
| Fragmento de 4 s | clip | fragment, segment (reservado para los 58 tramos continuos) |
| Tramo continuo de grabación | continuous segment | |
| Los tres grupos | live-speech clips, TV clips (TV y sin voz en vivo), background clips (ni una ni otra) | non-speech clips, TV-only clips, silence |
| Las dos definiciones | live-only target, TV-inclusive target | «when TV counts as speech» antes de definirla |
| Parte 1 | discrimination | separability, ranking, separation (como nombre de la parte) |
| Parte 2 | decision threshold | calibration, operating point (como nombre de la parte) |
| Parte 3 | speech source | target definition (como nombre de la parte) |
| Umbrales | default threshold, oracle threshold, cross-validated threshold | best threshold, LOSO threshold, validated threshold |
| Salida del detector | score | score para métricas |
| Fracción de fragmentos clasificados como voz | positive rate | detection rate |
| Aciertos y falsas alarmas | hit rate, false alarm, false-alarm rate, miss | TPR, FPR, recall |
| Clasificador que siempre dice voz | all-positive baseline | always-speech classifier |
| WebRTC VAD y los dos Whisper | decision-only detectors | binary detectors |
| PANNs, E-PANNs, AST, PaSST | audio taggers, taggers | classifiers |

## Cambios del esquema en las pasadas

El detalle está en `docs/LECTURA.md`, en la pasada que los pidió.
- **Pasada 1.** La introducción abre desde el papel del detector en los sistemas que lo usan y no desde la casa, para no repetir la primera oración del resumen.
- **Pasada 2.** En el primer párrafo de la introducción las herramientas van antes que la dificultad de la casa. El residuo en el oráculo con las dos definiciones pasa de RQ2 a abrir RQ3. En 4.3 la figura va después de la expectativa.
- **Pasadas 4 y 5.** RQ2 y RQ3 pasan a ser una pregunta cada una. El abordaje del método dice el requisito de cada pregunta y la decisión que sale de él, y la huella de cada fuente pasa a la expectativa que abre cada resultado. Las respuestas y la conclusión ya no repiten cifras. El segundo control de la conclusión pasa a pedir la BA en el umbral por defecto al lado del AUROC.
- **El glosario** no cambió de términos. Se fijó que «discriminate» va solo para la voz en vivo contra los sonidos de la casa y «separate» para los demás pares, y que «household sounds» nombra el sonido y «background clips» el grupo.
- **Vuelta 1 de la evaluación externa (v14).** RQ3 pasa a preguntar si el audio de la TV sube los puntajes tanto que ningún umbral separa los fragmentos con TV de los de voz en vivo, porque la pregunta anterior (dónde caen las falsas alarmas) dependía del tamaño de los grupos. El método de RQ3 dice ese requisito. La conclusión y el resumen dicen lo medido (audio de la TV, tasas) y no su interpretación.
- **Vuelta 2 de la evaluación externa (v15).** RQ3 pasa a «How far does TV audio raise the detectors' scores toward those of live speech?», porque la versión anterior afirmaba en la pregunta que ningún umbral separa los grupos, más de lo que muestra L/TV. El resumen devuelve las premisas que limitan sus afirmaciones (pocos puntos de operación, reescalado de AST) y deja en la conclusión el contraste con mejor discriminación.
