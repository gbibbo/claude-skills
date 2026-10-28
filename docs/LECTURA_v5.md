# Lecturas del v5

Hechas el 28 de octubre de 2026 sobre el PDF compilado por Actions en la rama `prueba-desde-cero-vad` de `gbibbo/claude-skills`, de a un párrafo y sin mirar lo que sigue, como un lector de ICASSP que no conoce el trabajo. Se leyeron las imágenes de página y el texto que `pdftotext` saca del PDF, nunca el `.tex`. Las tablas y figuras se leen donde LaTeX las imprime. Cada pasada tiene una pregunta, anota por párrafo qué sabe el lector y dónde se pierde, y escribe la causa antes de reescribir.

La pasada 0 lee el PDF del v4 con la pregunta de Gabriel y es la que mandó a rehacer el glosario. Las pasadas 1 a 6 leen los PDF sucesivos del v5.

## Pasada 0. El v4 leído con «no tiene lenguaje científico suficientemente bueno»

PDF del v4 en `pdf_v4_i/paper/paper_v4.pdf` del scratchpad, corrida [40777656197](https://github.com/gbibbo/claude-skills/actions/runs/40777656197). Para cada oración, qué concepto técnico expresa y si lo dice con el término y el predicado del área. Van los lugares que fallan, agrupados por concepto, con un ejemplo de cada sección.

| Concepto | Cómo lo dice el v4 (lugares) | Qué le pasa al lector del área | Término del área |
| --- | --- | --- | --- |
| La regla trivial | «answering "speech" to every clip» (resumen, intro 1 tres veces, abordaje, RQ2, conclusión) | Tiene que reconocer en ocho palabras un clasificador que tiene nombre | all-positive baseline |
| Superar | «beats by more than 0.055 the F1» (resumen) | Suena a competencia, no a comparación de medidas | exceeds |
| No informa sobre la causa | «This figure does not say whether…», «Such figures do not say why» | Una cifra no «dice» | does not identify |
| Discriminación | «rank clips … above», «separate», «carry evidence of live speech», «carry the evidence», «rank poorly», «told apart» (resumen, intro 3, RQ1, 4.1, conclusión) | Seis paráfrasis de un concepto que el área llama discriminación | discriminate, discriminative information |
| Mezclar fuentes de error | «mixes the three», «still mixes the first and the third» (intro 2) | Verbo de cocina | conflates, confounds |
| Independencia del umbral | «An AUROC leaves out the threshold» (intro 2) | La propiedad tiene nombre | is threshold-independent |
| Aislar | «measure each cause apart», «lets the three causes be measured apart» (resumen, intro 3) | | isolate |
| Invariancia | «does not depend on how TV is counted», «clips whose label does not depend on which speech counts as positive» (intro 3, resumen, conclusión) | | invariant to the target definition |
| Pérdida contra una referencia | «The default threshold costs two of them 18 and 19 points … against the best threshold» (resumen, conclusión) | «Cuesta» y «against» en vez de una pérdida relativa | lose … relative to |
| Umbral óptimo en los datos de prueba | «best threshold» (unas 15 veces, tabla y figura) | El área tiene el término exacto, que además dice que es inalcanzable en uso | oracle threshold |
| Umbral de las otras sesiones | «transferred threshold», «a threshold chosen on other recording sessions» | Término inventado para un protocolo con nombre | cross-validated threshold (leave-one-session-out) |
| Umbral mal puesto | «misplaced threshold», «does not match the scale», parte «threshold» | Describe el síntoma, no el concepto | miscalibrated threshold, threshold calibration |
| Lo que cuenta como positivo | «two conventions», «counting TV as positive», parte «TV speech» | La parte se nombra por el estímulo y no por el concepto | target definition |
| Responder a la TV | «the scores may rise with TV speech», «scores that rise with speech from any source» | | respond to |
| Resolver | «which only information about the source … can fix» | | resolve |
| Proporción marcada como voz | «share of clips answered "speech"» (abordaje, figura, 4.1) | | positive rate |
| Decisiones de un detector | «answers "speech" to», «answer "no speech" to» (unas 12 veces) | Las comillas convienen a un modelo que contesta con palabras, no a un detector binario | classifies as speech, misses |
| Máximo sobre cuadros | «pooled by their maximum», «takes the maximum of its frame scores» | | max-pooled |
| Transformación de puntajes | «Two choices of the benchmark pipeline change the scale», «rescaling», «rescaled» | | score transformations |
| Competencia por masa | «Co-occurring classes then share probability mass» | «Share» es neutro y el efecto es una competencia | compete for probability mass |
| Etiquetas por fragmento | «The labels mark sources per 4-s clip» | | weak (clip-level) labels |
| Intervalos | «2000 bootstrap resamples of the … segments» | | cluster bootstrap |
| Prevalencia | «94.5% of the clips are positive», «When most clips are positive» | | prevalence |
| Fallar distinto | «err in different ways» | | exhibit different failure modes |
| Otros predicados | «ran eight such detectors», «learn the speech classes together with», «brings AST to», «the gap comes from them», «so that media would not be taken for» | | evaluated, are trained jointly on, raises, originates there, to prevent … from being mistaken for |

En total son unos 60 lugares. No hay una sección limpia. Los más densos son el resumen y el párrafo 2 de la introducción, que son los que un revisor lee primero.

**Imagen del v4 para un lector de ICASSP.** Se entiende todo y se sigue la línea, pero suena a alguien que explica bien y no es del área. Cada concepto conocido llega como paráfrasis, y el lector tiene que traducirla al término que ya tiene.

**Reflexión.** Las causas están en `docs/COMENTARIOS_GB_v4.md`. La principal es que el esquema del v4 eligió a propósito nombres que «se entienden sin definir» y que la historia en palabras comunes pasó su registro al artículo. Como el defecto está en el glosario y en casi cada oración, no se parchea. Se volvió al esquema, se hizo el glosario del área (`docs/ESQUEMA_v5.md`) y cada oración se reescribió desde él, conservando el orden de los párrafos, que funcionaba.

## Pasada 1. La línea, sobre el primer PDF del v5

PDF `pdf_v5_a/paper/paper_v5.pdf`, corrida [40783486938](https://github.com/gbibbo/claude-skills/actions/runs/40783486938). La pregunta es si cada párrafo sale del anterior y lleva al siguiente, y si algo se afirma antes de mostrarse.

| Lugar | Qué sabe el lector y qué espera | Dónde se perdió | Por qué pasó | Qué se hace |
| --- | --- | --- | --- | --- |
| Resumen | Que en audio doméstico parte de la voz es de la TV, que ningún detector supera por más de 0,055 a la línea de base que marca todo como positivo, tres fuentes posibles, qué se encontró de cada una y un control. Espera la introducción | En ningún lugar. El paso de «AUROC de 0,934 o más» a «la discriminación no es el problema» lo pone el lector, pero un lector del área lo pone sin esfuerzo | | Nada |
| Intro 1 | Familias de detectores, la TV, el benchmark, las dos definiciones del objetivo y la observación con la línea de base. Espera por qué | Nada | | |
| Intro 2 | Tres fuentes con su remedio y su nombre en cursiva, y por qué ni el F1 ni el AUROC las separan. Espera cómo separarlas | Nada. Que los nombres de las partes lleguen acá y no en el rótulo de las preguntas ayuda, porque cada pregunta llega con un concepto que el lector ya tiene | | |
| Intro 3 y RQ | Los grupos, las etiquetas y una pregunta por fuente | Nada | | |
| Trabajo relacionado | Lo que se sabía, por parte | Nada que lo haga volver atrás | | |
| Método | Las medidas en el orden de las preguntas, los datos, los detectores y las transformaciones | Nada | | |
| Resultados | La tabla sale arriba de la columna derecha de la página 3, después de que 4.1 la presenta. La figura sale en la página 4, como en el v4 | Tiene que dar vuelta la página para ver la figura que cita 4.1, igual que en el v4. La leyenda se entiende sola | Flotante de página completa en dos columnas | Se deja. Lo resuelve la plantilla oficial o el ajuste de largo |
| Conclusión | Respuesta de conjunto, una por pregunta, dos controles y límites | Nada | | |

**Imagen al final de cada sección.**
- **Resumen.** El F1 de estos detectores en una casa no dice por qué fallan, y separando las fuentes los etiquetadores discriminan bien, pierden por el umbral y lo que queda es la voz de la TV.
- **Introducción.** Tres fuentes de error con remedios distintos y un corpus que permite aislarlas.
- **Trabajo relacionado.** Nadie midió esto, el umbral depende de los priors y el F1 favorece marcar todo, y responder solo a parte de la voz pide un modelo aparte.
- **Método.** Qué se mide para cada pregunta, sobre qué fragmentos y con qué detectores.
- **Resultados.** Los etiquetadores discriminan, pierden por el umbral y lo recuperan con validación cruzada, y lo que queda es la voz de la TV.
- **Conclusión.** Las respuestas y dos controles.

**Reflexión.** Cambiar el vocabulario no rompió la línea, porque el orden de los párrafos es el del v4 y cada término nuevo entra donde entraba su paráfrasis. Esta pasada no pide cambios. El primer PDF ocupa unas 24 líneas de la página 5 y el resumen tiene 217 palabras, que quedan para la pasada del largo.

## Pasada 2. Lo que el lector tiene

Mismo PDF. La pregunta es si algo se usa antes de que el lector lo tenga, si se le explica algo que ya sabe y si un concepto tiene dos nombres o un nombre dos conceptos.

| Lugar | Qué encuentra el lector | Por qué pasó | Qué se hace |
| --- | --- | --- | --- |
| Intro 2, la primera fuente | «insufficient discrimination, scores that lack information to separate speech» y, tres párrafos después, RQ1 dice «lack discriminative information». Dos formas para la misma idea | Al definir la parte con una aposición, la definición se volvió paráfrasis de otro término | Cada fuente se define por su mecanismo en una condicional («If the scores do not separate speech from other domestic sounds, the remedy is…») |
| Intro 2, la segunda fuente | «threshold calibration, a decision threshold that does not match the scale» iguala la parte con su error | La aposición pone el nombre del concepto al lado de la descripción de la falla | Las tres fuentes en paralelo. «The second concerns threshold calibration. If the decision threshold does not match…» |
| Trabajo relacionado, RQ2 | «We instead select the threshold on other recording sessions», cuando RQ2 ya le dio nombre | Se describió de nuevo algo que ya tenía término | «We instead select the cross-validated threshold on the other recording sessions» |

Nada se le explica al lector de ICASSP que ya sepa, salvo dos cláusulas que quedan porque justifican una decisión. Que la línea de base da 50 % de BA justifica cambiar de métrica, y que el AUROC no depende del umbral es la premisa de que igual confunde dos fuentes.

**Reflexión.** Los dos problemas de la introducción tienen la misma causa. Una aposición («X, a Y that…») parece definir y en realidad pone dos nombres a lo mismo. Con las tres fuentes escritas en paralelo, cada una con su concepto y su condicional, el nombre queda para el concepto y la condicional para la falla.

## Pasada 3. Cada oración en serio

PDF `pdf_v5_b/paper/paper_v5.pdf`, corrida [40784302553](https://github.com/gbibbo/claude-skills/actions/runs/40784302553). Cada oración leída sola y al pie de la letra, como un experto que no le perdona nada al texto. Van solo las que fallan.

| Lugar | Oración (comienzo) | Qué le pasa al experto | Por qué | Qué se hace |
| --- | --- | --- | --- | --- |
| Resumen, 1 | «In domestic environments, off-the-shelf speech detectors receive speech from the people present and speech reproduced by a television» | Afirma que en toda casa hay voz de TV | Cuantificador universal sin salvedad | «In domestic audio, speech may come from the people present or from a television (TV)» |
| Resumen, 2 | «no such detector exceeds…» | ¿Ningún detector del mundo? Los ocho del benchmark recién aparecen en la oración 4 | Cuantificador sin alcance | «none of eight off-the-shelf speech detectors exceeds…», y la oración 4 deja de contarlos |
| Resumen, 7 | «clips with TV but no live speech, which no detector discriminates from live speech» | Discrimina fragmentos de una categoría de sonido | Los dos términos de la comparación no son del mismo tipo | «from clips with live speech» |
| Intro 1, 2 | «part of the speech they capture is reproduced by a television» | Otra vez universal | El mismo cuantificador del resumen, escrito con la misma frase en la cabeza | «may be reproduced» |
| Intro 1, 4 | «the F1 score at its optimal threshold» | «its» puede ser el F1 o el detector | Pronombre ambiguo | «at the threshold that maximises it» |
| Intro 1, 5 | «exceed by more than 0.055 the F1 of the all-positive baseline, which classifies every clip as speech» | El complemento largo va antes del objeto y obliga a releer. La glosa define un término que el lector conoce | Armado y explicación de lo sabido | «exceed the F1 of the all-positive baseline by more than 0.055.» |
| Trabajo relacionado, RQ1 | «Taggers trained on the acoustic diversity of AudioSet» | Se entrena con datos, no con una diversidad | Metonimia | «trained on the acoustically diverse recordings of AudioSet» |
| Trabajo relacionado, RQ2 | «F1-optimal thresholding can therefore favour the all-positive baseline» | Un umbral no «favorece» a una línea de base | Verbo sin sujeto posible | «can therefore reduce a detector to the all-positive baseline» |
| Método, detectores | «the trapezoidal area under the resulting ROC operating points» | El área está bajo una curva, no bajo puntos | Atajo | «under the ROC curve through the resulting operating points» |
| Resultados RQ1, 1 | «Fig. 1 shows the positive rate in each group at the oracle threshold of each detector» | Tres detectores no tienen umbral | Cuantificador | «…of each detector, or at its single operating point». Y «discriminate the two groups» pasa a «discriminate between the two groups» |
| Resultados RQ3, 3 | «The live-speech label then counts TV speech as false alarms» | La voz de la TV no es una falsa alarma, la respuesta del detector a ella sí | El sujeto de la evaluación quedó en el estímulo | «scores the responses to TV speech as false alarms, and … scores the TV-only clips without speech as misses» |
| Conclusión 1, 2 | «the errors behind this figure stem from … a miscalibrated threshold» | El F1 del benchmark está en el umbral que lo maximiza, así que el umbral por defecto no está detrás de esa cifra | Una inferencia que el dato no sostiene, heredada del v4 | «The scores of the four taggers nevertheless contain discriminative information about live speech, and their errors stem from responses to TV speech and, for two of them, from a miscalibrated default threshold.» |
| Conclusión 2, 3 | «Before attributing false alarms to the detector» | Las falsas alarmas siempre son del detector | Falta a qué se atribuyen | «to poor discrimination» |

**Reflexión.** Dos de estas fallas son nuevas del v5 y tienen la misma causa. Al traducir al término del área se cambió el predicado sin revisar sus argumentos («discriminates from live speech», «favour the all-positive baseline»). Un término preciso exige que lo que lo rodea también lo sea. Las demás ya estaban en el v4 (la conclusión, «attributing false alarms to the detector», «counts TV speech as false alarms») y el v4 no las vio porque leía oraciones que sonaban bien. La de la conclusión es la más seria, porque la respuesta de conjunto atribuía al umbral por defecto una cifra que se midió en otro umbral.
