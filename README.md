# Prueba de redactar-articulo desde cero

Rama de prueba, no se mergea a main. El 27 de octubre de 2026 una sesión de Claude Code sin el contexto de ERC-LM recibió la skill `redactar-articulo` y el pedido de escribir desde cero un artículo para ICASSP 2027 con los resultados de `gbibbo/vad_benchmark`, sin leer el artículo ya publicado de ese benchmark.

- `INFORME_PRUEBA.md` dice qué de la skill se pudo seguir, qué faltó y qué propone cambiar.
- `docs/` tiene la ficha, el esquema, la lectura de control y las preguntas para Gabriel.
- `paper/` tiene el borrador. Para compilarlo con el workflow de plantilla se le cambió solo el preámbulo, que pedía `spconf.sty`.
- `tools/` tiene los análisis que recalculan las cifras desde las etiquetas y las máscaras del benchmark.
