# Skills de Claude Code de Gabriel

Copia canónica de las skills que Gabriel reutiliza entre proyectos. Es privado porque las skills traen fragmentos de artículos sin publicar.

| Skill | Para qué |
| --- | --- |
| `redactar-articulo` | Plan iterativo para escribir desde cero o corregir un artículo científico con Gabriel, de cualquier tema y lugar de publicación. Desde el 28 de octubre de 2026 es un plan de lectura y reflexión, no una lista de reglas. Nació con el artículo de ERC-LM (ICASSP 2027) y se generalizó el 27 de octubre de 2026, después de que el v7 resolviera los 19 comentarios de Gabriel sobre el v6. Ese día se probó escribiendo desde cero otro artículo, y la rama `prueba-desde-cero-vad` guarda esa prueba (borrador, informe y preguntas). El 29 de octubre sumó el género del lugar, un jurado ciego contra artículos publicados y una pasada de aperturas y títulos. Con esa versión un escritor sin contexto escribió el v8 de la prueba, el primero que Gabriel aprobó. Esa versión de la skill es la etiqueta `redactar-articulo-aprobada-2026-10-29`, y la rama `prueba-v7-a` guarda el v8 con su PDF, sus documentos y los informes del jurado. |
| `escritura-clara` | Cerrada el 19 de noviembre de 2026 sin validar, como material de consulta. Procedimiento para redactar o revisar textos que no son artículos científicos (correos, informes, instrucciones, documentación, textos administrativos o legales explicados), en español o en inglés. Fija el lector, ordena el documento, lee el borrador de a un párrafo como ese lector y, al revisar un texto existente, controla que no cambie lo que dice. Trae un catálogo de 93 reglas con cita verificada a seis guías oficiales de lenguaje claro (RAE y ASALE, Agesic, Comisión Europea, SEC, guías federales de Estados Unidos y GOV.UK), las reglas propias de cada idioma en archivos separados y las preferencias de estilo de Gabriel. Creada el 11 de noviembre de 2026 a partir de las referencias del proyecto de ley uruguayo de Lenguaje Claro. **En desarrollo, sin validar.** El piloto de ese día dio que no mejora los textos frente a pedirlos sin skill (`escritura-clara/referencias/piloto_20261111.md`). Lo que falta está en `escritura-clara/CONTINUAR.md`. |

## Usar `escritura-clara`

No se instala. Se cerró el 19 de noviembre de 2026 sin validar, porque en cuatro pilotos no mostró que mejore los textos frente a pedirlos sin ella (`escritura-clara/referencias/piloto_20261118.md`). Queda como material de consulta, el catálogo de reglas con sus citas a las guías de lenguaje claro, el control `scripts/fidelidad.py` y las indicaciones de Gabriel. `scripts/fidelidad.py` solo usa la biblioteca estándar. `scripts/verificar_citas.py` controla el catálogo y, para comprobar las citas contra las fuentes, antes hay que bajarlas con `scripts/bajar_fuentes.py`, que necesita `pypdf` y `git`. Las fuentes quedan en `_fuentes/`, fuera del repo.

## Usar `redactar-articulo` en un artículo nuevo

1. Copiar la carpeta de la skill dentro del repo del artículo, en `.claude/skills/`.
   ```bash
   gh repo clone gbibbo/claude-skills /tmp/claude-skills
   mkdir -p .claude/skills && cp -r /tmp/claude-skills/redactar-articulo .claude/skills/
   ```
2. Abrir Claude Code en ese repo y pedirle que cargue `redactar-articulo`. La skill pide primero la ficha del artículo (`docs/FICHA_articulo.md`, desde `plantillas/FICHA.md`) y la completa con Gabriel.
3. Los scripts de PDF necesitan Python con `pypdf` (`pip install pypdf`). `corpus_arxiv.py` y `jurado.py` solo usan la biblioteca estándar, y `corpus_arxiv.py` necesita red para bajar de arXiv.
4. Si la máquina no tiene LaTeX, se copia `redactar-articulo/plantillas/paper.yml` a `.github/workflows/` del repo del artículo y GitHub compila el PDF en cada push.

Para tenerla en todos los proyectos de una máquina se copia en `~/.claude/skills/` en lugar de `.claude/skills/`. Si un proyecto ya tiene su propia copia con el mismo nombre, conviene dejar una sola de las dos.

## Mantenerla al día

Cada indicación nueva de Gabriel se asienta en la skill en el mismo turno, en su sección y en el registro del final, con fecha y porqué. Si se trabajó sobre la copia de un proyecto, el mismo cambio se trae acá en el mismo turno, con un commit que diga de qué artículo salió. Los commits llevan solo la autoría de Gabriel, sin firma de IA.
