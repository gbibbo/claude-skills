# Ejemplo de registro, del borrador ingenuo al par

El 27 de octubre de 2026 una sesión sin contexto escribió con esta skill un artículo para ICASSP sobre ocho detectores de voz evaluados en CHiME-Home (rama `prueba-desde-cero-vad` de `gbibbo/claude-skills`). Seguía las reglas de estructura, y Gabriel dijo que «suena a tonto, cuando el que escribimos juntos sobre ERC-LM no suena a tonto». Cada par muestra una oración del borrador, qué la hace sonar ingenua y cómo la diría un par. Las cifras son las del borrador y no se verificaron de nuevo, porque acá importa la forma. La regla está en la sección «El registro» de la skill.

## Verdades obvias

**Borrador.** «Devices that listen in homes must know when a person speaks.»
**Qué falla.** Abre el resumen con algo que cualquier lector sabe. No pasa el filtro de Lipton, porque podría encabezar cien artículos.
**Un par.** «Speech detectors deployed in homes face live speech mixed with television, children and household noise.»

**Borrador.** «A score becomes a decision only through a threshold, and the best threshold depends on the scale of the score and on how often each class occurs.»
**Qué falla.** Le explica a un revisor de ICASSP qué es un umbral.
**Un par.** «The optimal threshold depends on score calibration and class priors.» Y sigue directo con lo que hizo Saerens.

## Explicar lo que el lector sabe

**Borrador.** «… reaches an F1 score, the harmonic mean of precision and recall, of 0.97 …»
**Qué falla.** Define F1.
**Un par.** «… the trivial detector that always answers "speech" reaches an F1 of 0.97 …»

**Borrador.** «How much balanced accuracy (BA), the mean of the share of speech clips answered "speech" and the share of other clips answered "no speech", does each detector lose with its default threshold of 0.5 …»
**Qué falla.** Define BA dentro de una pregunta de investigación, que pierde su foco.
**Un par.** «How much balanced accuracy (BA) does each detector lose at its default threshold of 0.5 relative to the best threshold on the same clips, and does a threshold transferred from other sessions of the home recover it?»

**Borrador.** «… which the area under the ROC curve (AUROC) measures as the probability that a random speech clip scores above a random clip without speech.»
**Qué falla.** Da la interpretación probabilística de AUROC, que el lector conoce.
**Un par.** «… which the area under the ROC curve (AUROC) measures.» Así lo dice el v7 de ERC-LM.

## Palabras de la calle donde hay un término o un número

**Borrador.** «A home challenges all three, because speech competes with children at play, kitchen noise and a television (TV) that also talks.»
**Un par.** «Domestic audio challenges all three families, since live speech overlaps with children's play, kitchen noise and television (TV) audio that itself contains speech.»

**Borrador.** «The taggers rank live speech above other household sounds almost perfectly (area under the ROC curve up to 0.985).»
**Un par.** «The taggers separate live speech from other household sounds with an AUROC of up to 0.985.»

**Borrador.** «… the four taggers hear live speech in this home …» y «… so that a TV problem cannot pass for a hearing problem.»
**Qué falla.** «Hear» humaniza a un detector de voz sin que el artículo lo defina. En ERC-LM sí estaba definido, como evidencia en la representación de un modelo de audio y lenguaje.
**Un par.** «… the four taggers separate live speech from background sounds …» y «… so that errors caused by the label definition are not attributed to the detector.»

## Etiquetas de fuerza en el texto

**Borrador.** «Whisper misses 43% of the live-speech clips, plausibly short, distant or child speech that it does not transcribe, which listening to the missed clips would test (hypothesis).»
**Un par.** «Whisper misses 43% of the live-speech clips. We conjecture that these are short, distant or child utterances that it does not transcribe, which listening to the missed clips would test.»

## Oraciones copiadas del ejemplo

**Borrador.** «The three questions dictate four choices.» «This leads to three research questions, one per step.» «A clip-level detection passes through three steps …»
**Qué falla.** Son oraciones del v7 de ERC-LM. El lector no las conoce, pero el armado de formulario se nota.
**Un par.** Dice lo mismo con sus propias palabras y solo si hace falta. «Each question constrains the evaluation design.» O directamente las decisiones, sin anunciarlas.

## Un error del montaje presentado como hallazgo

**Borrador.** «The cause is the scale of the scores. The pipeline that runs Silero VAD in this evaluation applies a second logistic function to an output that is already a probability …»
**Qué falla.** Es un error del código que produjo los números, no una propiedad de Silero VAD. Contado como resultado, el artículo entero suena ingenuo.
**Un par.** No lo escribe. Corrige el envoltorio y vuelve a medir antes de redactar, o le pregunta a Gabriel. Si el error está en una evaluación publicada que el artículo reanaliza, lo dice una vez en el método como corrección, con su efecto.

## El resumen entero

**Borrador.**
> Devices that listen in homes must know when a person speaks. In a home, however, answering "speech" for every clip matches by F1 the best of eight off-the-shelf detectors once television (TV) counts as speech. It is unclear whether the detectors fail to hear speech, misplace their threshold, or face a definition of speech they cannot follow. We evaluate two voice activity detectors, two speech recognisers and four general-purpose audio taggers, without retraining, on 1946 clips from a family home labelled for live speech and for TV. The taggers rank live speech above other household sounds almost perfectly (area under the ROC curve up to 0.985). Three detectors lose 12 to 19 points of balanced accuracy at the default threshold of 0.5 because their scores sit too low or too high for it, a loss that a threshold chosen on other recordings of the home recovers. The taggers' remaining false alarms are almost all TV clips, which no detector ranks well below live speech. Before comparing detectors in a home, choose thresholds on held-out recordings and score TV clips separately.

**Un par**, con las mismas cifras y sin la parte que dependía del error del envoltorio.
> Speech detectors deployed in homes face live speech mixed with television, children and household noise. On CHiME-Home, the best F1 of eight off-the-shelf detectors equals that of always answering "speech" once television counts as speech, so aggregate scores cannot tell whether errors come from the acoustic evidence, the decision threshold or the label definition. We evaluate two voice activity detectors, two speech recognisers and four AudioSet taggers without retraining, on 1946 clips annotated separately for live speech and for television. The taggers separate live speech from other household sounds with an AUROC of up to 0.985, but their default threshold costs some of them up to 19 points of balanced accuracy, which a threshold transferred from other sessions of the same home recovers. Nearly all remaining false alarms are television clips, which no detector ranks reliably below live speech. Before comparing detectors in a home, calibrate thresholds on held-out sessions and report television clips as a separate condition.
