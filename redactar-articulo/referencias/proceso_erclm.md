# Cómo se escribió el artículo de ERC-LM, del v5 al v7

El artículo que a Gabriel le gustó no salió de una lista de reglas. Salió de vueltas sucesivas entre el 23 y el 27 de octubre de 2026. En cada una, Gabriel leyó el PDF y marcó algo que no funcionaba. El agente releyó el artículo entero con esa sola pregunta, como un lector de a un párrafo, anotó dónde se perdía el lector, pensó por qué y reescribió. Muchas veces lo hizo desde el esquema. Los registros de cada vuelta están en `docs/LECTURA_v6.md`, `docs/LECTURA_v7.md`, `docs/ESQUEMA_v6.md`, `docs/ESQUEMA_v7.md` y `docs/COMENTARIOS_GB_v6.md` del repo `gbibbo/erclm-2027`.

## Las vueltas

1. **La revisión externa del v5 (23 de octubre).** Una revisión adversarial dio aceptación débil. Se respondió en tres rondas, cada objeción con su evidencia. Era sobre todo contenido y encuadre.
2. **Un encuadre nuevo (25 de octubre).** Un revisor externo propuso centrar el artículo en un resultado (la receta sin entrenamiento) y Gabriel aceptó. El v6 se armó alrededor de ese resultado.
3. **El resumen (26 de octubre).** Gabriel vio que el resumen abría con «We audit…». De ahí salió abrir con el problema y dejar lo que hicimos para la segunda o la tercera oración.
4. **Leer como un humano (26 de octubre).** Gabriel pidió aprender de artículos viejos de ICASSP leídos de a un párrafo.
   - Se leyeron tres así, con un mapa de cómo entra cada concepto.
   - Después se leyó el v6 de la misma manera. Aparecieron 13 lugares donde el lector tenía que volver atrás y cinco conceptos con varios nombres, por ejemplo «native decision», «native threshold» y «native operating point» para lo mismo.
   - Se corrigieron en el lugar.
5. **La línea (26 de octubre).** Gabriel marcó que la introducción afirmaba «three places» antes de mostrar por qué eran tres.
   - La reflexión fue que no era una frase mal escrita. El orden entero ponía conclusiones antes que derivaciones.
   - El cuerpo se reescribió desde un esquema de una oración por párrafo.
   - La lectura del PDF nuevo encontró ocho saltos más, y cada uno se cerró con la bisagra que faltaba («since otherwise a difference in criterion would pass for a difference in evidence»).
6. **Las partes y los términos (26 de octubre).** Gabriel preguntó si el artículo se dividía en pocas partes reconocibles. Había tres lugares en la introducción, seis subsecciones de resultados y cinco lecciones. El artículo pasó a tres partes de punta a punta, con un glosario.
7. **El trabajo relacionado y las citas (26 de octubre, noche).** Gabriel pidió una sección aparte y que ninguna cita se usara como si el lector conociera el trabajo. La lectura buscó cada cita usada como insumo sin decir qué había hecho el trabajo citado.
8. **El v7 (27 de octubre).** Gabriel dejó 19 anotaciones en el PDF del v6.
   - Algunas eran puntuales y otras pedían rehacer una sección.
   - Se separaron unas de otras. Las que pedían rehacer una sección volvieron al esquema y se reescribieron enteras, sin parchear frases.
   - La lectura de control del PDF nuevo encontró que la tabla y la figura se imprimían antes del párrafo que las presentaba.
   - Gabriel aprobó el v7.

## Por qué funcionó

- Cada vuelta tuvo una sola pregunta, salida de una lectura real y no de una lista.
- El artículo se leyó en PDF, de a un párrafo, escribiendo qué sabía el lector en cada punto y qué imagen del problema le quedaba al final de cada sección.
- Antes de corregir se pensó la causa. Cuando estaba en el orden, se reescribió desde el esquema.
- Entre vuelta y vuelta leyó Gabriel, que vio lo que el agente no veía. Cada comentario suyo se pensó hasta la lección general y se buscó en todo el texto.
- Las reglas que hoy están en `lo_aprendido.md` fueron el residuo de esas vueltas, no su motor.

## Lo que pasó cuando se usaron solo las reglas

El 27 y el 28 de octubre, una sesión sin contexto escribió con la skill de entonces, que era una lista de reglas, un artículo sobre otro material.
- **El v1** cumplía la estructura y sonaba ingenuo.
- **El v2** cumplía también el registro, y su comienzo no resistía una lectura seria.
- **El v3** cumplía además la lectura literal de cada oración, y aun así era poco claro y poco lineal.

Cada versión cumplía más reglas y ninguna se leía mejor como un todo, porque nadie la había leído como un lector que sigue un argumento. De ahí salió este plan.
