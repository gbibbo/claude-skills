# Skills de Claude Code de Gabriel

Copia canónica de las skills que Gabriel reutiliza entre proyectos. Es privado porque las skills traen fragmentos de artículos sin publicar.

| Skill | Para qué |
| --- | --- |
| `redactar-articulo` | Plan iterativo para escribir desde cero o corregir un artículo científico con Gabriel, de cualquier tema y lugar de publicación. Desde el 28 de octubre de 2026 es un plan de lectura y reflexión, no una lista de reglas. Nació con el artículo de ERC-LM (ICASSP 2027) y se generalizó el 27 de octubre de 2026, después de que el v7 resolviera los 19 comentarios de Gabriel sobre el v6. Ese día se probó escribiendo desde cero otro artículo, y la rama `prueba-desde-cero-vad` guarda esa prueba (borrador, informe y preguntas). |

## Usarla en un artículo nuevo

1. Copiar la carpeta de la skill dentro del repo del artículo, en `.claude/skills/`.
   ```bash
   gh repo clone gbibbo/claude-skills /tmp/claude-skills
   mkdir -p .claude/skills && cp -r /tmp/claude-skills/redactar-articulo .claude/skills/
   ```
2. Abrir Claude Code en ese repo y pedirle que cargue `redactar-articulo`. La skill pide primero la ficha del artículo (`docs/FICHA_articulo.md`, desde `plantillas/FICHA.md`) y la completa con Gabriel.
3. Los scripts necesitan Python con `pypdf` (`pip install pypdf`).
4. Si la máquina no tiene LaTeX, se copia `redactar-articulo/plantillas/paper.yml` a `.github/workflows/` del repo del artículo y GitHub compila el PDF en cada push.

Para tenerla en todos los proyectos de una máquina se copia en `~/.claude/skills/` en lugar de `.claude/skills/`. Si un proyecto ya tiene su propia copia con el mismo nombre, conviene dejar una sola de las dos.

## Mantenerla al día

Cada indicación nueva de Gabriel se asienta en la skill en el mismo turno, en su sección y en el registro del final, con fecha y porqué. Si se trabajó sobre la copia de un proyecto, el mismo cambio se trae acá en el mismo turno, con un commit que diga de qué artículo salió. Los commits llevan solo la autoría de Gabriel, sin firma de IA.
