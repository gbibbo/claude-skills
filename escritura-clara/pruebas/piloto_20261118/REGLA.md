# Piloto 4 de escritura-clara · regla fijada antes de ver resultados

Fijada el 17 de noviembre de 2026, antes de que existiera ninguna salida de este piloto. Es una vuelta extra, fuera de las dos que fijaba `CONTINUAR.md`. Gabriel la aprobó ese día («Si dale, hagamoslo»), después de que su lectura a ciegas del piloto 3 no confirmara la mejora que habían dado los jueces automáticos.

## Qué se prueba

La skill del commit `90f93d7` de `gbibbo/claude-skills`, copiada a `_piloto/congelada_90f93d7/`. Sobre la versión del piloto 3 (`2a8dc2a`) agrega tres cambios, que salen de los motivos de Gabriel y de los jueces.
- El comienzo dice lo que se le pide al lector y cuántas cosas son, o qué es la cosa, y una cifra va después de lo que la explica (indicación de Gabriel del 17 de noviembre).
- Lo que el texto no cubre se nombra en una sola oración, sin título ni lista.
- En una revisión, un dato que sale del conocimiento propio y no del original va marcado como ajeno al texto, o no va.

## Casos

Cuatro casos nuevos, en `casos.json`. Dos revisiones de textos reales (el artículo 48, apartados 4 y 5, del Estatuto de los Trabajadores de España y el manual de `git stash`) y dos redacciones desde notas (un correo de una maestra a las familias y un aviso a los vecinos de un edificio). Dos en español y dos en inglés. En los cuatro, el comienzo importa, porque el lector tiene que hacer algo o necesita saber primero qué es la cosa.

## Diseño

- Mismo modelo escritor (Fable 5.2) en los dos brazos, agente `general-purpose`, un agente por brazo con los cuatro casos.
- El pedido es el mismo en los dos brazos salvo la línea que manda cargar la skill y guardar las notas de entrega. No se piden notas de trabajo, porque el 17 de noviembre el filtro de seguridad de Fable 5.2 cortó a los escritores que las guardaban.
- Cada escritor escribe en su propia carpeta.

## Juez

Solo Gabriel, a ciegas, con `jurado/para_gabriel.md`. Cada caso trae el lector, el material de partida y las dos versiones como A y B, en un orden sorteado con la semilla 20261181. Las pautas de lectura son las del piloto 3. Para cada caso contesta A, B o empate, con el motivo en una línea. Antes de armar el archivo se corre el control de que ningún texto delate su brazo.

## Regla de decisión

- **La skill mejora para Gabriel** si gana al menos dos casos más de los que pierde.
- **No mejora** si gana la misma cantidad de casos que pierde, o menos.
- Con un caso de diferencia, el resultado es **incierto** y se dice así.

`fidelidad.py` corre sobre las dos versiones de cada caso. Después de la respuesta de Gabriel se lee cada par contra su material, y los errores de fidelidad que él no marcó se informan junto a su veredicto, sin cambiarlo.

Cuatro casos y un lector muestran una dirección, no un tamaño.
