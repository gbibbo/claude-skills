# El jurado ciego

Creado el 28 y el 29 de octubre de 2026, después de que Gabriel rechazara seis versiones seguidas de la prueba desde cero y pidiera «mecanismos robustos para poder determinar si el resultado es adecuado o no». El v5 y el v6 habían pasado todas las pasadas de la skill y la lectura de quien entregaba. El mismo modelo que escribe lee su texto con indulgencia, así que hacía falta una vara externa.

## Qué hace

Compara a ciegas el resumen y la introducción del artículo con los de artículos publicados del mismo lugar.
- **El corpus.** `scripts/corpus_arxiv.py` baja de arXiv unos 50 artículos aceptados del lugar, elegidos al azar con semilla fija, y se parten en dos mitades. Una sirve para aprender el género. La otra es del jurado y quien escribe no la lee, para no escribir parecido a los textos contra los que se lo compara.
- **Los grupos.** `scripts/jurado.py armar` pone el resumen del candidato entre cuatro resúmenes publicados, con las letras barajadas, y lo mismo con la introducción. Cada grupo lo juzga un subagente distinto que no sabe cuál es el candidato. Ordena los cinco textos por calidad de escritura, dice si alguno lo mandaría a reescribir y si alguno no parece escrito por investigadores con experiencia, y da el motivo del peor.
- **La referencia.** Grupos de cinco textos publicados, sin candidato, dan cuánto varía la posición de un publicado. Se juzgan una sola vez por corpus y se reutilizan.
- **La regla**, fijada el 28 de octubre antes de ver un veredicto. El candidato pasa una tarea si su percentil medio no es peor que el Q75 de los publicados y si lo señalan para reescribir no más seguido que al publicado en el Q75. Pasa el artículo si pasa el resumen y la introducción.
- **Los jueces** son subagentes de tipo Explore, que no cargan el CLAUDE.md del proyecto. Así sus reglas de estilo no sesgan el juicio y no reconocen el proyecto. Leen solo su archivo.

## La validación contra los veredictos de Gabriel

Antes de usarlo se lo hizo juzgar textos cuyo veredicto Gabriel ya había dado. Gabriel rechazó las seis versiones de la prueba desde cero y el v5 y el v6 de ERC-LM, y aprobó el v7 de ERC-LM. La referencia fueron 25 artículos de ICASSP. Cada candidato tuvo cuatro grupos de resumen y cuatro de introducción.

| Configuración | Aprueba lo que Gabriel aprobó | Rechaza lo que Gabriel rechazó |
| --- | --- | --- |
| Tres modelos (opus, sonnet, fable), cuatro tareas, regla fijada | No. El lector en frío, con un solo juicio, le dio 3 sobre 5 al v7 de ERC-LM | 7 de 8. Aprueba el v1 de la prueba |
| Opus solo, resumen e introducción, regla fijada | Sí | 8 de 8 |
| Sonnet solo, resumen e introducción | Sí | 6 de 8. Aprueba el v1 y el v2 |
| Fable solo, resumen e introducción | Sí | 6 de 8. Aprueba el v1 y el v5 |

Lo que mostró la validación.
- **La introducción es la que más separa.** La del v7 de ERC-LM quedó primera en casi todos sus grupos (percentil 0,04 con los tres modelos y 0,12 con opus). Las de la prueba quedaron entre 0,44 y 0,88.
- **«No parece de investigadores con experiencia»** casi nunca se dice de un publicado (mediana y Q75 en 0). Con opus se dijo de la introducción de la prueba en 75 a 100 % de los juicios, según la versión, y de la del v7 de ERC-LM en 25 %. No forma parte de la regla y se informa al lado.
- **La primera oración sola no separa.** Comparada con primeras oraciones publicadas, la del v6 quedó bien ubicada, aunque Gabriel la rechazó. Los jueces premian que informe, y su defecto es de género, porque ningún resumen publicado abre con un resultado. Eso lo ve mejor `jurado.py rasgos`, que compara cifras y primera oración con el corpus.
- **El lector en frío** encuentra tropiezos en todos los textos, publicados o no, y con un solo juicio su escala de 1 a 5 es demasiado gruesa. Queda como diagnóstico, porque sus citas le dicen a quien escribe dónde se traba el lector, pero no decide.

**El primer texto nuevo.** El 29 de octubre un escritor sin contexto escribió desde cero, con la skill y el género de ICASSP, el resumen y la introducción de la prueba (v7). Con opus solo pasó. La introducción quedó primera en tres de cuatro grupos (percentil 0,06), sin que nadie la señalara ni la tomara por ajena. El resumen quedó en 0,38, contra una mediana de los publicados de 0,44, y un juez lo puso último por cláusulas apretadas y porque la contribución no se dice de frente. Gabriel juzgó que el tono mejoró mucho, pero que las primeras oraciones del resumen y de la introducción seguían poco relevantes o inadecuadas. La primera del resumen no se entendía entera, la segunda entraba en el benchmark, y la introducción empezaba de lleno. **Punto ciego.** El jurado juzga el texto entero contra publicados típicos, y una apertura débil queda tapada por un resto mejor que el de ellos. La prueba de la primera oración sola ya había fallado en la validación. Las aperturas necesitan un control propio, y mientras no esté validado las lee quien entrega contra `genero_icassp.md`.

**La prueba de aperturas.** Sumada el 29 de octubre por el punto ciego. Pone el título, las dos primeras oraciones del resumen y el primer párrafo de la introducción entre cuatro aperturas publicadas, y pide pasar en la mitad mejor. Primera corrida con opus, tres grupos por texto y sin rondas nulas, así que la referencia son los publicados de los mismos grupos. La apertura del v7 de la prueba, que Gabriel rechazó, quedó última o anteúltima, y dos veces la señalaron. La del v8, reescrita con sus comentarios, quedó segunda en los tres grupos y nadie la señaló. La del v7 de ERC-LM también quedó última o anteúltima. Los jueces criticaron su título («Criterion, readout or representation?») y que la introducción traiga el estudio en revisión y el 99 % antes de situar el área. Gabriel aprobó ese artículo el 27 de octubre, antes de dar los criterios de aperturas y títulos. Puede ser un falso negativo de la prueba o los mismos criterios aplicados a ese artículo, y lo decide Gabriel. Gabriel aprobó el v8 el 29 de octubre («Bien! Mucho mejor. Aprobado :)»). Con eso el jurado completo y la prueba de aperturas coinciden con sus dos veredictos sobre textos nuevos, el v7 rechazado por sus aperturas y el v8 aprobado.

**Defecto declarado.** La configuración vigente (opus solo, resumen e introducción) se eligió después de ver la validación, aunque la regla no cambió. Es una hipótesis hasta que acierte en textos nuevos que Gabriel juzgue. Cada veredicto nuevo de Gabriel se suma a esta tabla. Si el jurado aprueba un texto que Gabriel rechaza, se revisan la consigna y la regla antes de volver a usarlo.

**La vara.** Pasar significa no quedar en el cuarto peor de artículos aceptados al azar, que es un piso. El v7 de ERC-LM quedó muy por encima del publicado típico, y conviene apuntar ahí y no al piso.

## Cómo se corre

```
python -I scripts/jurado.py extraer paper/paper_v3.tex --id v3 --salida jurado/items/v3.json
python -I scripts/jurado.py rasgos --corpus corpus_genero --candidatos jurado/items/v3.json
python -I scripts/jurado.py armar --reales corpus_jurado --candidatos jurado/items/v3.json \
    --salida jurado/v3 --semilla v3 --sin-nulas --tipos resumen,introduccion
# un subagente Explore con modelo opus por cada archivo de jurado/v3/prompts, que devuelve solo el JSON
python -I scripts/jurado.py puntuar --ronda jurado/v3 --veredictos jurado/v3/veredictos.jsonl \
    --referencia <ronda de referencia> --modelo opus --tipos resumen,introduccion
```

- Cada subagente recibe un solo archivo. Si uno juzga varios grupos del mismo candidato, lo reconoce y deja de ser independiente.
- Cada vuelta usa otra semilla, para que el texto no se ajuste a cuatro publicados en particular.
- `puntuar` escribe `informe.md` con los motivos de los jueces cuando el candidato quedó último o lo señalaron. Son síntomas, y la causa se piensa como en las pasadas.
- Con la herramienta Workflow, `jurado.py diario` pasa a `veredictos.jsonl` el diario de un workflow cuyos agentes se rotularon «tarea|modelo».
- **Costo.** Una vuelta de opus sobre resumen e introducción son ocho subagentes, unos 200 mil tokens. La validación completa con tres modelos y cuatro tareas fueron casi 800 subagentes y unos 12 millones de tokens, y agotó la cuota de una sesión.

## La referencia de esta prueba

Para ICASSP, la mitad del jurado, la mitad del género y la ronda de referencia juzgada están en la carpeta de la prueba, fuera del repositorio. Para otro lugar se arma un corpus nuevo, se juzga la referencia una vez y se valida contra al menos un texto que Gabriel aprobó y uno que rechazó.
