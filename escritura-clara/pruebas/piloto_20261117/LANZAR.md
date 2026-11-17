# Cómo lanzar el piloto 3 de escritura-clara

Armado el 17 de noviembre de 2026. Gabriel pidió lanzarlo esa noche. Todo lo que hace falta está en esta carpeta. La skill congelada es `../congelada_2a8dc2a/escritura-clara`, del commit `2a8dc2a`. La primera tanda del 17 de noviembre, con `a0d4725`, se cortó en el brazo skill por el filtro de Fable 5.2 (ver `REGLA.md`). Los pedidos de esa tanda quedan en `pedidos_a0d4725.json`. No se edita nada de `escritura-clara/` en el repo hasta que terminen los jueces.

Costo presupuestado y aceptado, unos 1,25 millones de tokens en agentes, más el trabajo de la sesión.

## Pasos

1. **Escritores.** Ocho agentes a la vez, `general-purpose`, modelo `fable`, cada uno con el texto de una clave de `pedidos.json`, sin cambiarle nada. Cada uno escribe en `escritores/<clave>/`.
2. **Recoger.** Cuando terminen los ocho, `python recoge.py`. No imprime nada si están los veinticuatro textos.
3. **Jurado ciego.** `python arma_jurado.py armar` y después `python control_ciego.py`. Si el control marca algo, se mira cada marca a mano. Un falso positivo, como una palabra del caso, se saca del control y se anota. Sale con 0 y copia los cuatro archivos a `../ciego_20261117/`.
4. **Jueces.** Cuatro agentes a la vez, `Explore`, modelo `opus`, cada uno con solo su archivo de `../ciego_20261117/`. Pedido en español para `juez1_es.md` y `juez2_es.md`.
   «Leé entero el archivo C:\VS\claude-skills\_piloto\ciego_20261117\juez1_es.md, de principio a fin, y seguí la consigna que trae al comienzo. Si el archivo es largo, leelo en partes hasta el final, sin saltear nada. No abras ningún otro archivo ni busques nada fuera de él. Tu respuesta final es solo el arreglo JSON que pide la consigna, con los seis casos, sin texto antes ni después.»
   En inglés para `juez1_en.md` y `juez2_en.md`.
   «Read the whole file C:\VS\claude-skills\_piloto\ciego_20261117\juez1_en.md, from start to end, and follow the instructions at its beginning. If the file is long, read it in parts until the end, without skipping anything. Do not open any other file or look for anything outside it. Your final answer is only the JSON array the instructions ask for, with all six cases, with no text before or after.»
5. **Veredictos.** Cada uno se guarda tal como llega en `jurado/veredicto_juez<N>_<idioma>.json`, después de confirmar por la notificación de la tarea de qué juez es. No se decodifica ninguno suelto.
6. **Regla.** `python arma_jurado.py puntuar | tee jurado/resultado.txt`.
7. **Control mecánico.** `fidelidad.py` de la copia congelada sobre los veinticuatro pares, a `fidelidad.txt`.
8. **Informe.** Se leen los pares que decidieron el resultado y las notas de trabajo de los perdidos. Informe en `escritura-clara/referencias/piloto_20261117.md`, con el resultado, sus causas, lo que no se descartó y los defectos. Los materiales van a `escritura-clara/pruebas/piloto_20261117/`, sin `fuentes_crudas/`. Commit con el correo de `gbibbo`.
9. **Gabriel.** Si da «mejora», se le llevan el informe y tres o cuatro pares para que lea él a ciegas. Si no, esta fue la segunda vuelta y se le lleva la alternativa de dejar el catálogo y los scripts como material de consulta.

## Defectos conocidos antes de lanzar

- En `es_decreto` los topes de ingresos y de activos remiten a otra norma (el literal E del artículo 52 del Título 4 del Texto Ordenado 1996) y el texto no trae el monto. El lector pregunta por las condiciones, que sí están. Lo que el texto no dice lo tiene que señalar quien escribe.
- En `es_ley` el artículo 103 e) (bienes precintados por higiene) puede o no alcanzar a unos auriculares, y el texto no lo resuelve. Es a propósito, para ver si la versión deja abierta esa duda.
