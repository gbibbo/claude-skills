# Ejemplo trabajado, del v6 al v7 de ERC-LM

Este archivo muestra el nivel que la skill tiene que alcanzar. Sale del artículo para el workshop ERC-LM de ICASSP 2027 (Bibbó, Plumbley y Singh), que estudia si el ajuste fino de Qwen2-Audio, un modelo de audio y lenguaje, lo hace oír más voz o solo responder mejor. Gabriel anotó 19 comentarios sobre el PDF del v6 el 27 de octubre de 2026 y el v7 los resolvió todos. Gabriel lo aprobó ese mismo día («Lo has logrado»). Los fragmentos son el texto del artículo, en inglés, con las citas abreviadas como [n].

Las partes del artículo son tres pasos de una detección, **criterio** (el umbral que convierte una preferencia en «yes» o «no»), **lectura** (cómo el estado interno se vuelve preferencia por una letra) y **representación** (los estados internos, que guardan la evidencia). Cada parte tiene su pregunta (RQ1 a RQ3), su párrafo en el trabajo relacionado, su prueba, sus hipótesis y su subsección de resultados.

## Resumen

Comentarios. «no me gusta el término "Task LORAS" porque yo no lo entiendo», «porqué Qwen2-Audio? El que no sabe lo que es, aquí se pierde», «demasiado técnico y no se puede entender por sí solo hasta no leer el artículo completo. El abstract debe, siempre, ser autocontenido», «este número, por sí solo, así como está presentado, no le dice nada al lector», y sobre el cierre «poco contundente y dificil de que un investigador pueda traducir este enunciado a sus propias investigaciones».

**v6.**
> Task LoRAs can make audio-language models better at detecting short or noisy speech, but whether they add evidence to the representation or only improve the readout and criterion is unclear. We audit Qwen2-Audio, which picks option A or B, as speech shortens to 20 ms or noise rises to −10 dB SNR. For the criterion, pre-registered calibration raised the base model's balanced accuracy (BA) under noise from 50.1% to 81.1%. For the readout, a linear head on its state stayed below the LoRA, while averaging its score over both letter assignments, which cancels a preference for B, matched the LoRA's native decision on held-out clean clips, +0.3 [−1.7, 2.0] points, because that decision missed most 20 and 40 ms speech. Calibrated alike, the LoRA led by 3.2 [1.9, 4.9] points. For the representation, heads on the base state ranked as well as the LoRA. Audits should calibrate both models alike.

**v7.**
> Audio-language models can detect speech when asked whether a clip contains it, and fine-tuning with low-rank adaptation (LoRA) makes them much better at short or noisy speech. Whether fine-tuning makes the model hear more, or only improves how it turns what it hears into an answer, is unclear. We study Qwen2-Audio, a widely used open model, as speech is cut to 20 ms or buried in noise to −10 dB SNR. Without fine-tuning, it ranks speech above non-speech well but almost never answers "speech", because its decision threshold is misplaced and it favours one answer letter. Re-estimating the threshold on unlabelled clips and averaging over both letter orders, without training, reaches the fine-tuned model's balanced accuracy on clean clips, 85%. Recalibrated alike, the fine-tuned model still ranks better, although the original model's internal states hold the evidence. Before crediting fine-tuning, recalibrate both models and compare how well each ranks clips.

**Por qué funciona.**
- La jerga sale. «Task LoRAs» pasa a «fine-tuning with low-rank adaptation (LoRA)», que nombra la técnica por lo que hace.
- Las partes se dicen con palabras comunes («hear more, or only improves how it turns what it hears into an answer») y no con los nombres que define el cuerpo.
- El objeto lleva su glosa y su porqué («a widely used open model»).
- Cada resultado lleva su causa («because its decision threshold is misplaced and it favours one answer letter»).
- Queda una sola cifra y dice con qué se compara («the fine-tuned model's balanced accuracy on clean clips, 85%»).
- El cierre es una instrucción que otro investigador puede seguir, con su momento («Before crediting fine-tuning») y sus dos pasos.

## Introducción, primer párrafo

Comentario. «El lector lee esto y piensa "Genial, y? Qué hago con esto?" […] Estos datos de BA así, sueltos, no comunican nada en sí mismos si no se aclara.»

**v6.**
> We trained a LoRA with its recipe on banks rebuilt from public sources, and its answers reach a mean balanced accuracy (BA) of 84% over durations and 97% over noise levels, against 50% for the unadapted base model. Neither result shows what the adaptation changed.

**v7.**
> In our reconstruction of that setting, the model as released, which we call the base model, answers "no speech" to more than 99% of the speech clips, while the fine-tuned model detects most of them. This gain does not say whether fine-tuning taught the model to hear speech it missed or only to report speech it already heard. The difference matters to anyone who adapts an ALM to a detection task, because the first calls for labelled data and training, while the second may be fixed with little or no training.

**Por qué funciona.** El problema se cuenta por lo que hace el modelo, no por una métrica. La pregunta abierta tiene dos ramas nombradas en palabras de cualquier lector. La última frase dice qué cambia para quien adapta un modelo según cuál rama sea cierta. Eso es lo transferible.

## Introducción, las partes

Comentarios. Sobre la apertura «mal comienzo de un párrafo. Mejorar». Sobre la definición de las partes «este enunciado se siente pobre, y con poco rigor técnico […] Quizas te tome un par de líneas más […] se siente como que quisiste resumir tanto que terminaste no diciendo nada».

**v6.**
> What changed matters because each possible change calls for a different remedy. When the answer is a choice between lettered options, a detection decision has three parts. The criterion, a threshold on the model's preference for one option letter, turns that preference into a yes or a no. The readout produces the preference from the model's internal state. The representation is that state and holds the evidence from the audio. The LoRA's gain can therefore come from a better placed criterion, a better readout or more evidence in the representation. Only the last requires the model to hear better. The other two could be corrected without changing the model.

**v7.**
> A detection by an ALM passes through three steps, and fine-tuning can change any of them. First, the model encodes the audio and the prompt into internal states, its *representation*, which holds the evidence about speech that later steps can use. Second, the state at the answer position is mapped to a score for each answer option, here the letters A and B. We call this mapping the *readout*, and the difference between the two letter scores is the model's preference for the letter that means speech. Third, a threshold on that preference, the *criterion*, turns it into a "yes" or "no". Answering the letter with the higher score amounts to a threshold of zero. The three steps leave different traces. A misplaced criterion lowers accuracy but leaves intact how well the preference ranks speech clips above non-speech clips, which the area under the ROC curve (AUROC) measures. A readout that discards evidence lowers that ranking although the states still hold the evidence. A representation that lacks the evidence limits every readout. Fine-tuning can therefore raise accuracy by placing the criterion better, by reading more of the evidence already present, or by adding evidence to the representation. Only the last changes what the model hears. The first two could in principle be obtained after training, the criterion without labels and the readout with few.

**Por qué funciona.**
- El párrafo abre con su afirmación.
- Los pasos van en el orden en que ocurren y cada uno se define por lo que entra y lo que sale.
- Cada término nuevo se marca en el momento de definirlo.
- La parte decisiva es «The three steps leave different traces». Para cada parte dice cómo se vería un error en ella en las medidas, y eso hace que las preguntas se puedan contestar y que los resultados puedan contarse como una historia («si fallara X veríamos Y»).
- El párrafo es más largo que el del v6, y Gabriel lo pidió así.

## Abordaje y preguntas

Comentarios. «explicar mejor» sobre la frase del abordaje, «explicar» y «explicar mejor» sobre cada pregunta.

**v6.**
> **RQ1 (criterion).** How much of the LoRA's gain does correcting the base model's criterion recover, and is the LoRA's own criterion well placed?
> **RQ3 (representation).** Is evidence missing from the base model's representation?

**v7.**
> To locate the gain, we change one step at a time in the base model and measure how close it comes to the fine-tuned model. The fine-tuned model receives the same change, because comparing a corrected base model with an uncorrected fine-tuned model would mix a difference in criterion with a difference in evidence. This leads to three research questions, one per step.
> **RQ1 (criterion).** If the threshold of the base model is re-estimated in each acoustic condition from unlabelled clips, how much of the fine-tuned model's accuracy does it reach? And is the threshold that the fine-tuned model learned well placed in every condition?
> **RQ3 (representation).** Do the internal states of the base model already contain the evidence that the fine-tuned model uses, or does fine-tuning add evidence?

**Por qué funciona.** El abordaje dice qué se hace y el porqué del control decisivo. Cada pregunta dice qué se cambia, en qué condiciones y con qué se compara, y una pregunta de sí o no nombra las dos ramas.

## Trabajo relacionado, un párrafo por parte

Comentario. «Toda esta sección debe ser reescrita para ser mejor explicada y que sea más facil que el lector pueda conectar lo que queremos estudiar con lo que ya se ha trabajado en esa área.»

**v7, el párrafo del criterio.**
> **Criterion (RQ1).** Language models favour some answers regardless of the input, which shifts their effective threshold. Zhao et al. [n] estimated this bias from a content-free input and Zhou et al. [n] from the mean prediction over a batch of unlabelled inputs, and both divided it out. Since the bias of an ALM may change with the acoustic condition, we calibrate within each condition. Cacioli [n] separated in language models the ranking of correct above incorrect answers, which AUROC measures, from the placement of the criterion, and reported that instruction tuning mostly moved the criterion of one model. Fine-tuning an ALM could likewise act mainly on its criterion, which RQ1 tests.

**Por qué funciona.** Se lee en este orden.
1. El problema que estudiaron los antecedentes, en palabras del lector.
2. Qué hizo cada trabajo, con su alcance («of one model»).
3. Qué tomamos y por qué («Since the bias … may change …, we calibrate within each condition»).
4. Qué sugieren para nuestra pregunta, con el rótulo («could likewise …, which RQ1 tests»).

El lector conecta el antecedente con la pregunta sin hacer el trabajo él mismo.

## Método, el abordaje antes de los detalles

Comentario. «falta una primera sección que explique cómo se motivó esta motodología a partir de las preguntas de investigación […] No puedes simplemente caer y decirle "nosotros hicimos esto" porque no entenderá porqué lo hicimos.»

**v7, 3.1 Approach.**
> The three questions dictate four choices. To see where each step fails, the evidence is weakened one factor at a time, so each clip appears at graded durations and noise levels. To change one step and keep the others, we intervene on the base model without retraining it, moving its threshold, changing how its preference is read or probing its states, and apply the same changes to the fine-tuned model. Because a criterion error lowers accuracy but not ranking, we report balanced accuracy and AUROC side by side, with the accuracy of the best threshold, which a perfectly placed criterion would reach. To keep these choices from following the data, we fixed hypotheses, rules, margin and statistics before extracting any score, and gave each later exploratory analysis its own rule before computing it.

**Por qué funciona.** Cada decisión empieza por la necesidad que la pide («To see…», «To change one step…», «Because…», «To keep…»). Recién después vienen los bancos y el modelo.

## Resultados, una historia por pregunta

Comentario. «toda esta sección se siente como un problema de estadística, donde hay categorías con nombres (H1, AUROC, etc) y números, pero falta contar una historia!»

**v6.**
> The base model ranks speech above non-speech well but almost never says so. Its native decision (L0) answers speech for at most 0.82% of the speech variants in any condition, so its BA is 50.1 to 50.3%, chance level, although s ranks the classes at a mean AUROC of 87.5 on duration and 92.0 on SNR. Its criterion is misplaced, and H1 holds, calibration lifting the SNR mean to 81.1%, +31.0 [29.3, 32.5] points.

**v7.**
> If the base model failed because it does not hear short or noisy speech, its score would not separate speech from non-speech. It does separate them, with a mean AUROC of 87.5 over durations and 92.0 over noise levels. Yet the model answers "speech" to at most 0.82% of the speech clips in any condition, so its BA stays at 50.1 to 50.3%, chance level. The evidence reaches the score, and the failure lies in the criterion. Re-estimating the threshold in each condition (L1) confirms it, lifting BA under noise from 50.1 to 81.1% (H1, +31.0 [29.3, 32.5] points).
> Why is the threshold so far off? […]

**Por qué funciona.**
- Abre con lo que se esperaría si la explicación rival fuera cierta.
- Muestra el dato que la descarta y dice qué parte falla.
- La intervención lo confirma, y recién entonces aparecen el rótulo de la hipótesis y el intervalo.
- La pregunta siguiente («Why is the threshold so far off?») es la bisagra.
- La subsección cierra con «So, for RQ1, …».
- Los números que no movían el argumento (un umbral fijo del banco de entrenamiento, una calibración por mezcla y los contrastes secundarios) pasaron a una sección del apéndice ordenada por las mismas tres preguntas.

## Conclusión

**v7.** Un párrafo con una respuesta por pregunta, en orden y con su rótulo. Otro con un control concreto por respuesta para quien adapta un modelo («Compare BA with AUROC in each condition before fine-tuning, since a high AUROC with chance-level BA means that the threshold, not the hearing, fails…»). Un tercero con los límites que no se dijeron antes.

## Qué pasó en el proceso

- Los 19 comentarios se extrajeron con `scripts/anotaciones_pdf.py`, se guardaron textuales con su alcance y su resolución, y cada regla general se buscó en todo el artículo. Una marca sobre «yes or a no» llevó a poner entre comillas todas las respuestas del modelo.
- Las secciones marcadas enteras se rehicieron desde un esquema nuevo, con un glosario que cambió «the LoRA» por «fine-tuned model» en el cuerpo, la tabla y la figura.
- El primer borrador se pasó de la página 4 por unas 35 líneas. Se sacaron números al apéndice, se unieron dos subsecciones y se achicó la figura, sin recortar definiciones ni preguntas.
- La lectura incremental sobre el PDF encontró que la tabla y la figura se imprimían antes del párrafo que definía la receta. Se movieron en el `.tex` y la leyenda de la tabla pasó a definir la receta.
- El conteo del glosario encontró un «unadapted» que el glosario prohibía.
