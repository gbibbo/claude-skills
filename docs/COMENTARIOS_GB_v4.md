# Comentarios de Gabriel sobre el v4

Gabriel leyó el PDF del v4 (`paper/paper_v4.tex`, corrida [40777656197](https://github.com/gbibbo/claude-skills/actions/runs/40777656197)) y el 28 de octubre de 2026 dejó un comentario en un mensaje, no como anotación sobre el PDF. Queda acá textual, con su alcance y cómo se resolvió en el v5 (`paper/paper_v5.tex`). Siguen vigentes los anteriores. El contenido no cambia (v2) y el texto se sigue como una línea (v3).

Alcance. **Puntual** se arregla en el lugar. **Regla general** se arregla en el lugar, se busca el mismo defecto en todo el artículo y se asienta en la skill. **Párrafo** o **sección entera** se rehace desde el esquema.

| # | Lugar y texto marcado | Comentario textual | Alcance | Cómo se resolvió en el v5 |
| --- | --- | --- | --- | --- |
| 1 | Todo el artículo, sin texto marcado | «No tiene lenguaje científico suficientemente bueno.» | Regla general sobre todo el artículo. El orden del v4 se conserva, porque la línea funcionaba. Se volvió al esquema para elegir el término del área de cada concepto y de cada parte (`docs/ESQUEMA_v5.md`, glosario), y cada oración se reescribió desde ese glosario | La pasada 0 de `docs/LECTURA_v5.md` lee el v4 con esta pregunta y encuentra unos 60 lugares. Las pasadas 1 a 6 leen el v5 |

## Qué vio Gabriel que las pasadas del v4 no vieron

El v4 dice casi todo con verbos y nombres de todos los días donde el área tiene un término con sus propiedades ya conocidas. «Beats by more than 0.055 the F1 of answering "speech" to every clip» en vez de «exceeds the F1 of the all-positive baseline». «Mixes the three» en vez de «conflates». «An AUROC leaves out the threshold» en vez de «AUROC is threshold-independent». «Rank above» en vez de «discriminate». «Best threshold» para lo que el área llama «oracle threshold». «Transferred threshold» para un umbral elegido por validación cruzada dejando una sesión afuera. «Pooled by their maximum» para «max-pooled». Las tres partes se llamaban «ranking», «threshold» y «TV speech», que son el objeto medido y no el concepto, cuando el lector de ICASSP ya tiene los conceptos de discriminación, calibración del umbral y definición de la clase objetivo.

Leído así, el v4 suena a alguien que explica bien pero que no es del área. Para un lector de ICASSP una paráfrasis es menos clara que el término, porque el término trae sus propiedades (que el AUROC no depende del umbral, que el umbral oráculo es un techo inalcanzable en uso) y la paráfrasis obliga a reconstruirlas.

**Por qué las pasadas del v4 no lo vieron.** Hay cuatro causas, y todas empujaban en la misma dirección.
- **El esquema eligió lo contrario a propósito.** El glosario del v4 nombró las partes «threshold» y «TV speech» «porque se entienden sin definir». El criterio era que el lector no tuviera que aprender un nombre, y eso favorece la palabra común sobre el término.
- **La historia en cinco oraciones le pasó su registro al artículo.** Se escribe en palabras comunes para probar la idea, y el v4 se escribió desde ella sin traducirla.
- **Ninguna pasada preguntaba por el término.** «Lo que el lector tiene» unificó sinónimos, y casi siempre hacia la palabra llana («pooling», «TV speech»). «Cada oración en serio» preguntaba si la oración era verdadera, no con qué palabras lo decía el área. «El revisor apurado» preguntó si sonaba a un colega y contestó que sí mirando la línea y las cifras, no los términos.
- **Una regla se generalizó de más.** Las indicaciones contra la jerga («Task LoRAs») y contra explicar lo sabido se leyeron como «evitar términos técnicos», cuando piden lo contrario, usar el término que el lector ya conoce y no definirlo.

**La lección.** La claridad para cualquier lector y la precisión para el lector del área son dos ejes distintos, y el v4 optimizó el primero. El lector de ICASSP entiende antes «threshold-independent» que «leaves out the threshold». El defecto está tanto en los verbos (el predicado) como en los nombres. Por eso no alcanza con renombrar las partes, y cada oración se reescribe preguntando qué concepto técnico expresa.

**Dónde está asentada.** La lección ya figura en la skill que se está probando, en la fila del 28 de octubre de `referencias/indicaciones_gabriel.md`, en el punto 5 de «Antes de escribir» y en la pasada «El lenguaje del área» de `SKILL.md`, y en `referencias/ejemplo_lenguaje_cientifico.md`. No la modifiqué, porque la skill es el objeto de la prueba. Lo que esta vuelta agrega está al final de `docs/REVISION_v5.md`.
