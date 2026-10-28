# Revisión del v3 de la prueba desde cero

Hecha el 28 de octubre de 2026 sobre el `.tex` y el PDF compilado del primer borrador del v3, leyendo cada oración sola y al pie de la letra («Cada oración se toma en serio»). El contenido está fijo, así que se juzga solo la prosa.

## Veredicto

Es mucho mejor que el v2. En el resumen y la introducción casi todas las oraciones son ciertas tal como están escritas, cada convención se presenta antes de usarse y la descomposición ya no llama etapa del detector a la etiqueta («Ranking and decision rule belong to the detector, the definition to the evaluation»). Que el F1 trivial sea 0,972 se presenta como lo que es, una propiedad de la métrica. Quedan ocho defectos de prosa que no se entregan sin corregir.

## Lo que hay que corregir antes de entregar

1. **El título imita al de ERC-LM** («Ranking, Decision Rule or Definition of Speech? Locating…»), que la skill prohíbe, y tiene 20 palabras.
2. **El resumen tiene 197 palabras**, contra 176 del v2, 150 del v7 de ERC-LM y el tope provisorio de 170.
   - «Against clips with neither» no tiene antecedente en la oración.
   - «Which no detector ranks below live-speech clips with an AUROC above 0.71» es una construcción retorcida.
   - La oración del umbral mete el detector, la pérdida, el referente y la causa del pipeline en una sola cláusula.
3. **La introducción salta a CHiME-Home y a la televisión sin decir por qué importa la televisión** (segunda oración). El lector llega al corpus sin saber cuál es el problema que lo pide.
4. **«… or because the label counts as speech something other than what raises them»** no se puede leer de corrido. «Them» son los puntajes, y la idea (la etiqueta y los puntajes responden a fuentes distintas) queda escondida.
5. **«A misplaced threshold lowers BA below that of the best threshold on the same clips and does not affect AUROC»** es una tautología seguida de algo que un lector de ICASSP sabe. Lo que el argumento necesita es la huella, BA a 0,5 muy por debajo de la BA del mejor umbral con el AUROC alto.
6. **El trabajo relacionado de RQ1 sigue siendo un catálogo** de cómo funciona cada detector, que va en el método. Esa organización es prosa y no contenido. El párrafo de RQ2 abre con un hecho de manual («A shift in class priors … moves the threshold»).
7. **Una oración que no es gramatical.** «Separating live from reproduced speech requires evidence about the source, such as a media-sound detector like that of Papayiannis et al. provides».
8. **El segundo control de la conclusión convierte un error del pipeline en lección** («inspect the range of each detector's scores … since a rescaling such as a second logistic function can place every score above it»). Para un experto, revisar que el pipeline no aplique dos veces la sigmoide no es una lección del artículo.

Menor. «So their errors must come mainly from the decision rule or the definition» afirma con «must» algo que recién se muestra en RQ3.

## Qué dice de la skill

- Las reglas nuevas se aplicaron en la mayoría de las oraciones y el salto frente al v2 es grande.
- Hay dos reglas que existían y no se cumplieron. Una es no imitar el título del ejemplo. La otra es el trabajo relacionado sin catálogo, y en este caso la sesión lo tomó como contenido fijo. Falta decir que la organización de las secciones es prosa.
- Ninguna de las ocho preguntas mira si una oración es gramatical y se lee de corrido.
- El rigor alargó el resumen 21 palabras, y la skill no dice cómo volver al tope sin perder exactitud.
- La regla de no presentar lo sabido como hallazgo se cumplió en la introducción y no en los controles de la conclusión.

## Después de la corrección

Volví a leer el v3 corregido entero, oración por oración en el resumen y la introducción y con la misma vara en el resto. Los ocho defectos están resueltos.

- El título es «Why Off-the-Shelf Speech Detectors Err in a Home with a Television».
- El resumen tiene 170 palabras.
- La introducción dice por qué importa la televisión antes de presentar el corpus.
- Los mecanismos de los detectores pasaron al método, y el trabajo relacionado de RQ1 dice qué se sabía, indirectamente, sobre la pregunta.
- La conclusión deja dos controles.
- No hay citas nuevas, son las mismas 17 verificadas del v1.

Queda lo siguiente, todo menor.

1. La primera oración del resumen dice que los errores «can come from its scores», que solo se entiende al leer la introducción («scores that do not separate speech from other sounds»).
2. «The three causes enter at different points between a clip and the error count» sigue siendo una imagen.
3. La conclusión repite la construcción que se arregló en el resumen, «no detector ranks live-speech clips above TV-only clips with an AUROC above 0.71».
4. «Report the rest separately», al final del resumen, no dice qué es «the rest».
5. El primer párrafo de la introducción tiene nueve oraciones y tres cifras de F1, y es más denso que el del v7 de ERC-LM.
6. El `\todo` de la cita del benchmark sigue, porque depende de PREGUNTAS 1.

Leído así, ninguna oración me provoca «what is this?». Pero soy el mismo modelo que lo escribió, y el juicio que vale es el de Gabriel.
