# Lectura incremental de artículos de ICASSP muy citados

Hecha el 26 de octubre de 2026 a pedido de Gabriel. Cada artículo se guardó en un archivo de texto sin mirarlo y se leyó de a pocos párrafos, en orden, anotando después de cada tramo qué concepto aparece, cómo se presenta, si ya estaba presentado y qué imagen del problema queda. La pregunta de control es si en algún momento un lector humano tiene que volver atrás para recordar algo. Si tiene que volver, el texto no fue claro. Las citas son de OpenAlex del 26 de octubre.

| Artículo | Citas | Género |
| --- | --- | --- |
| Graves, Mohamed y Hinton, «Speech recognition with deep recurrent neural networks», ICASSP 2013 (arXiv 1303.5778) | 8.889 | Método |
| Hershey y otros, «CNN architectures for large-scale audio classification», ICASSP 2017 (arXiv 1609.09430) | 2.588 | Estudio comparativo |
| Chen, Parada y Heigold, «Small-footprint keyword spotting using deep neural networks», ICASSP 2014 | 555 | Detector con umbral |

## Graves y otros, 2013

**Resumen, frase por frase.**
1. Define las RNN por su función, modelar secuencias.
2. Presenta el entrenamiento de punta a punta (CTC) por el problema que resuelve, la alineación desconocida.
3. Presenta las LSTM y un éxito previo, en escritura a mano.
4. «However». En voz rinden peor que las redes profundas de alimentación directa. Es el hueco.
5. El objeto nuevo, las RNN profundas, se define como la combinación de dos piezas ya presentadas, la profundidad de las redes del punto 4 y el contexto largo de las RNN del punto 1.
6. Un solo número, con su referencia (17,7 % en TIMIT, el mejor conocido).

**Introducción.**
- Párrafo 1. Historia de las HMM, éxito de las redes profundas y por qué las RNN tendrían sentido (el habla es dinámica). Cierra en el hueco.
- Párrafo 2. Retoma el entrenamiento de punta a punta con sus ventajas. Presenta las LSTM con una aposición («an RNN architecture with an improved memory»). Cierra en el hueco otra vez.
- Párrafo 3. Un contraste nuevo, profundidad en el tiempo y en el espacio. La pregunta se enuncia de forma literal («The question that inspired this paper was whether…»). Siguen los aportes y la hoja de ruta.

**Método.**
- Cada símbolo se define en la frase que sigue a la ecuación.
- Las LSTM vuelven con su mecanismo y su razón, aunque ya se habían presentado.
- La RNN bidireccional se presenta por el defecto que resuelve («only able to make use of previous context»). Problema, arreglo, mecanismo.
- Las RNN profundas abren recordando en una cláusula qué aportan las arquitecturas profundas. El lector no vuelve a la introducción.
- La arquitectura que importa se marca («the main architecture used in this paper»).
- El entrenamiento empieza por el marco común, Pr(z|x), y anuncia «two ways». La notación compartida se declara antes.
- CTC llega con nombre, mecanismo, intuición («Intuitively…») y diferencia con los vecinos, en un párrafo. El transductor se presenta por la limitación de CTC («It is therefore an acoustic-only model»), en contraste con lo conocido («Whereas CTC…»).
- Lo nuevo se separa de lo previo («In the original formulation… An improvement introduced in this paper is…»).
- Un párrafo por función. Arquitectura, preentrenamiento, decodificación y regularización, cada uno abierto por su razón.

**Experimentos y cierre.**
- El diseño se anuncia antes del detalle («nine RNNs… varying along three main dimensions»). Los nombres de las redes se leen solos.
- El primer resultado es la conclusión con su número. Después una comparación controlada (mismo número de pesos) y conclusiones numeradas.
- El límite se dice donde aplica («all experiments were run only once»).
- Conclusión de dos frases.

**Mapa.** RNN, entrenamiento de punta a punta, LSTM, hueco en voz, RNN profunda como suma de piezas conocidas y resultado. Las secciones recorren la misma escalera. **Vueltas atrás, ninguna.**

## Hershey y otros, 2017

**Resumen.** Abre con un contexto liviano y específico (las CNN funcionan en imágenes y prometen en audio). La segunda frase dice qué hacen y a qué escala. Siguen las arquitecturas, los hallazgos y la utilidad para la detección de eventos (AED). No tiene una frase de hueco explícita.

**Introducción.**
- Párrafo 1. De ImageNet a la pregunta de si sirve para audio. El banco con cifras y nombre, abreviaturas declaradas al aparecer («henceforth 70M»), la tarea y por qué importa.
- Párrafo 2. Las tres preguntas del artículo, enumeradas. Ordenan todo lo que sigue.
- Párrafo 3. Historia de AED y conjuntos más chicos. Cierra en por qué este banco permite la pregunta.
- Párrafo 4. Se adelanta a la objeción obvia, por qué no usan RNN.
- Párrafo 5. Se diferencia del antecedente más cercano con «however» y declara la novedad.
- Párrafo 6. Una decisión de método justificada por analogía con trabajo previo.
- Párrafo 7. Un límite franco (no pueden medir qué tan débiles son las etiquetas) con ejemplos concretos de clases.
- Párrafo 8. Vista previa del método. Anticipa la decisión discutible («Although… might argue for audio-specific architectures») y los experimentos en el orden de las preguntas.

**Método.**
- Datos con cifras, ejemplos en una tabla y la advertencia sobre la calidad de las etiquetas enseguida.
- Cada decisión de entrenamiento con su porqué («since each example can have multiple labels»).
- AUC definida con palabras de probabilidad y con sus valores de referencia. Antes de los resultados enseñan a leer los números («the mAPs we report are typically small, even though the false alarm rates are good»).
- Las cinco arquitecturas siguen la misma plantilla (qué cambió y por qué, tamaño, GPU). La línea de base va primero.

**Experimentos y cierre.**
- Cada experimento abre con su pregunta («To investigate how…») y a veces con la hipótesis antes del resultado («We hypothesize that…»).
- El párrafo de resultados dice dónde mirar y da la lectura con la fuerza justa («weak support», «we infer»).
- Se adelantan a una confusión (comparar a igual tiempo de reloj no cambia el orden).
- Audio Set se define donde se usa, por contraste con lo conocido.
- El cierre recorre las secciones 4.1 a 4.4 en el orden de las preguntas.

**Mapa.** Las CNN en imágenes, la pregunta para audio, el banco, la tarea, las tres preguntas, los antecedentes, la objeción, el antecedente cercano, el promedio temporal, las etiquetas débiles y la vista previa. Después datos, entrenamiento, métricas con cómo leerlas, arquitecturas en paralelo, experimentos en el orden de las preguntas y cierre sobre esas preguntas. **Vueltas atrás, una.** AED se define en el resumen y la introducción la usa sin definirla.

## Chen, Parada y Heigold, 2014

**Resumen.** Abre con la necesidad («Our application requires a keyword spotting system with a small memory footprint, low computational cost, and high precision»), sigue «To meet these requirements, we propose…», cómo funciona y los resultados en limpio y con ruido.

**Introducción.**
- Párrafo 1. Contexto amplio con ejemplos concretos (búsqueda por voz, Siri) y cómo se usa hoy.
- Párrafo 2. La necesidad específica (manos libres), una escena (manejar) y los requisitos (precisión, latencia, memoria, cómputo).
- Párrafo 3. Recién ahora el nombre del campo, con su definición («Keyword Spotting (KWS) aims at detecting…»), y por qué la literatura no sirve, evaluada con los requisitos del párrafo 2.
- Párrafo 4. La línea de base habitual y su costo, y otros enfoques y su latencia. Siempre con la misma vara.
- Párrafo 5. La propuesta con nombre (Deep KWS) y una ventaja por requisito. Anticipo de resultados y hoja de ruta.

**Método.**
- Vista general con tres componentes numerados y una figura, y enseguida un ejemplo concreto («okay google», tres etiquetas).
- Dice qué comparten la propuesta y la línea de base, así la diferencia queda aislada.
- Cada decisión con un requisito (ventana asimétrica porque cada cuadro futuro suma 10 ms de latencia).
- La sección de decisión recuerda en una cláusula de dónde viene la entrada («The DNN explained in Section 2.2 produces…») y enuncia la regla en llano («if the confidence exceeds some predefined threshold»).
- Falsas alarmas y falsos rechazos se definen entre paréntesis la primera vez, con la perilla que los regula y su dirección.
- Cada componente sigue el orden porqué, cómo, valor elegido, sensibilidad y límite con su paliativo.

**Experimentos y cierre.**
- Hoja de ruta de los experimentos. Nombres cortos definidos al aparecer («referred to as VS data»).
- La prevalencia de prueba se justifica por el uso real (1,4 %).
- Antes de afirmar, se explica cómo leer la curva («Lower curves are better») y cada rótulo. La afirmación llega con un caso señalado, el punto de operación que importa y su porqué, y la cifra principal ahí.
- Lo inesperado se explica con una conjetura rotulada («we conjecture»).
- La conclusión vuelve a los requisitos.

**Mapa.** Necesidad, escena, requisitos, nombre del campo, por qué lo existente no sirve, línea de base, propuesta con una ventaja por requisito, componentes con ejemplo, decisión por umbral, intercambio entre falsas alarmas y falsos rechazos, datos, cómo leer la curva, resultados en el punto de operación y vuelta a los requisitos. **Vueltas atrás, ninguna.**

## Patrones comunes

1. **El concepto llega cuando el lector ya necesita el nombre.** Chen describe la necesidad antes de decir «keyword spotting». Graves presenta cada arquitectura por el defecto que resuelve.
2. **Lo nuevo se arma con piezas ya presentadas.** La RNN profunda es profundidad más contexto, y el transductor es CTC más un modelo de lenguaje.
3. **Cada reaparición trae su glosa.** Una cláusula recuerda qué hace el concepto («The DNN explained in Section 2.2 produces frame-based label posteriors»). Nadie confía en que el lector recuerde una sigla de tres secciones atrás.
4. **Una vara única.** Chen evalúa todo con los requisitos del segundo párrafo. Hershey ordena todo por sus tres preguntas. Graves por su escalera de arquitecturas.
5. **Pocos nombres y que se lean solos.** Deep KWS, VS data, CTC-3l-500h-tanh. Las abreviaturas se declaran al aparecer.
6. **Antes del número, cómo leerlo.** Hershey explica por qué su mAP es bajo. Chen explica qué curva es mejor y cómo se obtiene cada una.
7. **Pregunta antes que dato y conclusión al final.** Cada experimento abre con su pregunta y cierra con la respuesta, con la fuerza justa.
8. **Los límites donde aplican,** no juntos al final.
9. **Lo abstracto baja enseguida a un ejemplo concreto.**
10. **El cierre vuelve a la pregunta o a los requisitos del principio.**

## Lo que no se encontró

Ninguno de los tres usa encabezados afirmativos en los resultados. Usan temas («Experiments», «Evaluation») y dejan la afirmación para la primera frase. Solo Graves enumera la pregunta literal. Ninguno tiene una lista de aportes con viñetas. Hershey enumera preguntas en prosa.
