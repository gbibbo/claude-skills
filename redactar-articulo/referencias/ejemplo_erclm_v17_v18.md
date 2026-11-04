# Del v17 al v18 de ERC-LM, el resumen y la conclusión para el lector apurado

El 3 de noviembre de 2026 Gabriel preguntó si el v17 era suficientemente claro para presentarlo, y si un investigador independiente que lee con poco tiempo se lleva conclusiones útiles y fáciles de encontrar. El v17 era correcto frente a su registro de afirmaciones. Dos lectores en frío (`plantillas/LECTOR_APURADO.md`) mostraron qué no llegaba. Gabriel decidió sumar un tercer control a la recomendación y aprobó la prosa del v18 como ejemplo («Un ejemplo de prosa aprobada por mi es esta misma v18»). El artículo pregunta si el ajuste fino hace que Qwen2-Audio oiga mejor la voz corta o con ruido. Separa el umbral de decisión (criterio), cómo se lee el estado final (lectura) y lo que los estados guardan (representación).

## El resumen

**v17.**

> Audio-language models can detect speech without task-specific training, when asked whether a clip contains it. Fine-tuning improves their accuracy on short or noisy speech, but accuracy does not show whether the model hears more or only answers better. We study Qwen2-Audio, a widely used open model, with a forced-choice prompt, as speech is cut to 20 ms or buried in noise to −10 dB SNR, separating the decision threshold from how well the model ranks clips. Without fine-tuning, its scores rank speech above non-speech, yet its answers stay at chance, mostly from a misplaced threshold. Re-estimating it on unlabelled clips recovers about 30 balanced-accuracy points. The fine-tuned model ranks clips better, and no threshold correction closes that gap. Yet linear probes trained on the test distribution reach that ranking from the original model's final states. Before crediting an adaptation with better hearing, compare ranking and calibrate both models alike.

**v18.**

> Audio-language models can detect speech without task-specific training, when asked whether a clip contains it. Fine-tuning can raise their accuracy on short or noisy speech, but accuracy does not show whether the model hears more or only answers better. We study Qwen2-Audio, a widely used open model, with the forced-choice prompt used to fine-tune it, as speech is cut to 20 ms or buried in noise to −10 dB SNR. Without fine-tuning, its scores rank speech above non-speech, yet its answers stay at chance, mostly from a misplaced threshold. Re-estimating it on unlabelled clips lifts balanced accuracy from 50 to about 80%, most of the way to the fine-tuned model. Fine-tuning still improves ranking. Yet probes cross-validated on the test conditions reach that ranking from the original model's final states, so the gain need not come from hearing more. Before crediting an adaptation with better hearing, compare AUROC with accuracy, re-estimate both thresholds alike and probe the original model.

| Lo que vio el lector en frío | Causa | Cambio |
| --- | --- | --- |
| No encontró la respuesta al título. La dedujo del «Yet» y la exageró («the information was already in the base model») | La respuesta estaba solo en la conclusión | «so the gain need not come from hearing more», con la fuerza de la conclusión |
| «about 30 points», ¿desde dónde y hasta dónde? | La cifra no tenía referente | De 50 a cerca de 80 %, la mayor parte del camino hasta el ajustado |
| «no threshold correction closes that gap» es trivial si la brecha es de AUROC | La oración afirmaba una definición | Sale. El ajuste fino «still improves ranking» |
| «trained on the test distribution», ¿fuga de datos? | No se nombraba la supervisión | «cross-validated on the test conditions» |
| La recomendación, aplicada al caso, le da el crédito al ajuste fino | Faltaba el paso que sostenía la conclusión, la sonda | Tercer paso, «probe the original model» |
| «calibrate» se leyó como calibración de probabilidades | El área usa la palabra para otra cosa | «re-estimate both thresholds alike» |
| ¿Por qué falla el modelo base? ¿Con otro prompt? | El alcance del prompt estaba solo en la conclusión | «the forced-choice prompt used to fine-tune it» |

## La conclusión, los dos primeros párrafos

**v17.**

> With the forced-choice prompt of the fine-tuning, the base Qwen2-Audio's near-chance detection of short and noisy speech lies mostly in a misplaced criterion, which a threshold re-estimated without labels largely corrects (RQ1). Fine-tuning adds better ranking, which correcting the criterion of either model does not close and which the linear readout we trained on the same data does not match (RQ2). Probes trained on the test distribution reach that ranking from the base model's own final states (RQ3). The fine-tuned model detects speech better, but its gain need not come from hearing more.
>
> These answers suggest one check before crediting an adaptation with better hearing. Compare BA with AUROC in each condition, and calibrate the original and the adapted model by the same rule. A high AUROC with chance-level BA points to the threshold, which can be re-estimated without labels. A gap that remains with the best threshold of each condition is one of ranking.

**v18.**

> With the forced-choice prompt used to fine-tune it, the base Qwen2-Audio answers at chance in every condition, even on a second of clean speech. The cause is mostly a misplaced criterion, which a threshold re-estimated without labels largely corrects (RQ1). Fine-tuning adds better ranking. Its advantage remains at each model's best threshold, and the linear readout we trained on the fine-tuning data does not close it (RQ2). Probes trained on labelled clips of the test conditions rank clips as well from the base model's final states as from the fine-tuned model's (RQ3). The fine-tuned model detects speech better, but its gain need not come from hearing more.
>
> Each answer leaves a check for anyone who adapts an ALM to a detection task. Report AUROC beside BA in each condition, since a high AUROC at chance-level BA points to a threshold that a balanced unlabelled batch per condition can re-estimate before any training. Compare the adapted and the original model after re-estimating both thresholds by the same rule, not through their native answers. Before reading a remaining ranking gain as better hearing, probe the original model's states with labelled clips of the target conditions.

| Problema del v17 | Cambio en el v18 |
| --- | --- |
| «short and noisy speech» achicaba la falla, que ocurre en todas las condiciones | «answers at chance in every condition, even on a second of clean speech» |
| «better ranking, which … does not close», un ordenamiento no se cierra | La ventaja se mide con el mejor umbral de cada modelo |
| «the same data», sin antecedente | «the fine-tuning data» |
| «one check» con dos acciones, y nada para RQ3 | Un control por pregunta, con su porqué |
| La última oración repetía la definición del AUROC | Sale |
| La condición de L1 (lote balanceado) solo en el método | Va con el primer control |

## Lo que no se adoptó de los lectores

Dividir una pregunta de investigación, definir «hear more» de forma medible (la introducción ya lo hace), sumar intervalos a la tabla (no caben) y probar otro prompt (contenido que el recorte aprobado sacó). Los lectores son el mismo modelo, y sus pedidos se deciden contra el registro, no se aplican de oficio.

## Lo que costó

Unas seis líneas en un cuerpo que ya terminaba al pie de la página 4. Se pagaron subiendo nueve líneas cortas, como sugirió Gabriel, sin sacar contenido (pasada «El largo»).
