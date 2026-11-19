# Cómo continuar `escritura-clara`

Traspaso del 11 de noviembre de 2026. Lo escribió la sesión que armó la skill, para la sesión que la sigue. Leelo entero antes de tocar nada. No tenés la conversación anterior, y todo lo que necesitás está acá o en los archivos que nombra.

## Qué te pide Gabriel

Seguir trabajando hasta que `escritura-clara` sea una skill de verdad, es decir, una que mejore los textos frente a pedirlos sin ella, comprobado con una prueba. Hoy no lo es.

**Cerrado el 19 de noviembre de 2026.** En cuatro pilotos la skill no mostró que mejore los textos para Gabriel. En el último, el piloto 4 de la vuelta extra que él aprobó, empató los cuatro casos a ciegas (`referencias/piloto_20261118.md`). Se aplicó la alternativa que fija el paso 4. La skill no se instala y queda como material de consulta, con el catálogo revisado ese día contra las guías (`referencias/fuentes.md`, «La revisión final»), `scripts/fidelidad.py` y `referencias/indicaciones_gabriel.md`. Si alguna vez se retoma, el punto de partida es lo que mostraron los pilotos. El modelo ya escribe bien lo general, y lo que movió los resultados fueron las indicaciones concretas de Gabriel.

## Dónde está todo

- Repo `gbibbo/claude-skills`, privado, clonado en `C:\VS\claude-skills`. Rama `opus/20261111-escritura-clara`.
- `escritura-clara\SKILL.md` es el procedimiento. `referencias\` tiene el catálogo, las fuentes, las preferencias de Gabriel y el informe del piloto. `scripts\` y `tests\` tienen los controles.
- `escritura-clara\pruebas\piloto_20261111\` tiene el piloto completo (casos, salidas de los dos brazos, archivos ciegos, veredictos, clave, regla).
- `escritura-clara\construccion\` tiene con qué se armó el catálogo (las extracciones por fuente, `catalogo_src.py` y `arma_catalogo.py`).
- `C:\VS\claude-skills\_fuentes\` tiene los textos de las guías. No está en git. Si falta, `python escritura-clara\scripts\bajar_fuentes.py` la rehace.
- Intérprete con `pypdf` y `pytest` en `C:\VS\icassp2027workshop\.venv\Scripts\python.exe`.

## Lo que está hecho y verificado

No lo rehagas.

- **Catálogo.** 93 reglas (62 comunes, 21 del español, 10 del inglés), cada una con nivel, límite y fuentes. Las 510 citas aparecen palabra por palabra en su fuente. Se comprueba con `python -I scripts\verificar_citas.py`, que no imprime nada si está bien.
- **Fuentes.** Seis guías leídas enteras (`referencias\fuentes.md` dice cuáles, cómo se citan y qué quedó afuera).
- **Scripts.** `fidelidad.py`, `verificar_citas.py` y `bajar_fuentes.py`. Las 11 pruebas pasan con `python -m pytest -q tests`.

## Lo que falló

El piloto dio que **la skill no mejora**. Ganó 3 casos, perdió 7 y empató 2, con una regla fijada antes de ver resultados. Leé `referencias\piloto_20261111.md` entero. Lo esencial es esto.

- Los jueces prefirieron el texto sin skill porque explica más para ese lector (define, da un ejemplo, contesta de entrada la pregunta del lector, calcula un total).
- La versión con skill fue más fiel (8 errores leves contra 20) y menos clara (4,42 contra 4,92).
- **Hipótesis sin probar.** El grado `reescribir` de `SKILL.md` dice que no se agrega nada, y los agentes lo obedecieron.

**SHA cambiados el 17 de noviembre.** Ese día se reescribió la historia del repo para que los commits figuren como de `gbibbo` y no de `gedgeaudiolabs`. Los SHA que citan este archivo, los informes y las reglas de los pilotos son los viejos y se traducen con `mapa_commits_20261117.tsv`, en `main`. El commit con que se probó el piloto del 12 de noviembre (`cc027f2`) es ahora `8af82a7`, según ese mapa.

## Qué hacer, en orden

**Avance al 12 de noviembre de 2026.** Los pasos 1 y 2 están hechos. La hipótesis se cumplió en parte y aparecieron cuatro causas más (`referencias/piloto_20261111.md`, «Prueba de la hipótesis»). `SKILL.md` las corrige, `fidelidad.py` ya no da los falsos positivos del piloto y las pruebas son 21. Gabriel decidió la regla del error en el original y confirmó su puntuación en inglés. El paso 3 corrió el 12 de noviembre con su OK. Dio **incierto** (ganó 6, perdió 4 y empató 2) y costó 1,22 millones de tokens en agentes. La adecuación al lector pasó a ganar y la concisión pasó a perder. Informe en `referencias/piloto_20261112.md`. Dos de sus tres causas ya están corregidas en `SKILL.md` (la tabla en texto plano y la respuesta repetida). La tercera espera la decisión de Gabriel, qué hace la skill cuando el lector pregunta por una parte de un texto que obliga. También se le pidió que lea a ciegas tres o cuatro pares de `pruebas/piloto_20261112/jurado/para_chatgpt.md`, que se decodifican con la clave `chatgpt` de `clave.json`. Esta fue la primera vuelta de corregir y probar. Si la segunda no pasa, se le lleva la alternativa de dejar el catálogo y los scripts como material de consulta.

**Avance al 17 de noviembre de 2026.** Gabriel decidió la tercera causa (cuando el lector pregunta por una parte, se contesta esa parte y se nombra el resto en una línea) y se aplicó en `SKILL.md`. El piloto 3, la segunda vuelta, corrió ese día con su OK. La primera tanda del brazo skill la cortó el filtro de seguridad de Fable 5.2 porque se le pedía guardar notas de trabajo. Desde `2a8dc2a` la skill no guarda el proceso en archivos aparte y la segunda tanda terminó sin cortes. Dio **mejora** (ganó 8, perdió 1 y empató 3, ningún error grave contra dos del base) y costó 1,07 millones de tokens medidos. Informe en `referencias/piloto_20261117.md`, con tres propuestas sin aplicar. La versión que pasó es `2a8dc2a`. Falta lo que pide el paso 4, que Gabriel lea a ciegas cuatro pares (`pruebas/piloto_20261117/jurado/para_gabriel.md`, casos `es_correo`, `es_instrucciones`, `en_technical` y `en_instructions`, que se decodifican con `clave_gabriel.json`). Su veredicto es el que vale.

### 1. Probar la hipótesis antes de cambiar nada

Es barato. Leé las notas de trabajo del brazo skill en `pruebas\piloto_20261111\salidas\skill\trabajo\` para dos o tres casos perdidos (`es_tecnico`, `en_technical`, `en_admin`) y compará cada salida con la del base. Buscá si el agente descartó una explicación por la línea de `reescribir`, o si la causa es otra. Las otras explicaciones posibles están en el informe del piloto. Anotá lo que encuentres en ese informe, con fecha, marcado como evidencia o como hipótesis. Si la hipótesis cae, decilo así y marcala con `[REFUTADO fecha por qué]` sin borrarla.

### 2. Corregir el procedimiento

Con lo que salga del paso 1. Esto es lo que ya se sabe que hay que resolver en `SKILL.md`.

- **Qué se puede agregar al reescribir.** Hoy `reescribir` prohíbe agregar y el paso 3 pide definir cada término. Tiene que quedar una sola regla. La propuesta es que se conserva todo el contenido y se puede agregar lo que ese lector necesita para entender o actuar (una definición, un ejemplo, una cifra calculada desde la fuente), siempre correcto y siempre informado en la entrega. Lo que venga del conocimiento propio y no de la fuente se avisa como algo a verificar.
- **La pregunta del lector primero.** Los jueces premiaron al texto que contesta de entrada lo que el lector vino a buscar y que arranca de lo que ya sabe. El paso 2 lo pide («Lo principal») y aun así no pasó. Mirá por qué.
- **El peso del procedimiento.** Si el paso 1 muestra que el inventario, los controles y las notas vuelven cauteloso el texto, hay que alivianar. El procedimiento sirve si el texto sale mejor.
- **Dato que falta y nadie a quien preguntar.** Los cuatro agentes lo pidieron. Propuesta. Se escribe sin inventar, se dice el hueco en el texto si el lector lo necesita y se avisa en la entrega.
- **Saludos.** La indicación de Gabriel de no poner saludos vale para lo que él va a enviar. Un correo completo que firma otra persona lleva lo que el género pide.
- **Error en el original.** No dice si se puede corregir avisando. Es una decisión de Gabriel. Preguntale. [RESUELTO 2026-11-12. Se corrige y se avisa, salvo en un texto que obliga, donde solo se avisa.]
- **Texto plano.** Falta decir cómo se marcan títulos y listas cuando el destino no admite formato.

Y en `scripts\fidelidad.py`, los falsos positivos que lista el informe del piloto. Cada arreglo con su prueba en `tests\test_fidelidad.py`.

No toques el catálogo salvo que una regla esté mal. Si lo tocás, corré `verificar_citas.py`.

### 3. Repetir el piloto

- **Casos nuevos.** Los doce de hoy ya no sirven como prueba, porque las correcciones se hacen mirándolos. Quedan como casos de desarrollo. Armá doce nuevos con el mismo reparto (mitad por idioma, mitad por modo).
- **Fuente completa.** Antes de correr, comprobá en cada caso que la fuente contiene lo que su lector pregunta. Hoy tres casos fallaron en eso.
- **La misma regla.** `pruebas\piloto_20261111\REGLA.md`. Si querés cambiarla (por ejemplo para que los errores leves pesen), el cambio se escribe con fecha y motivo antes de que exista ninguna salida. Nunca después de ver datos.
- **Skill fija.** Hacé commit antes de lanzar y no edites nada de `escritura-clara\` hasta que los jueces terminen.
- **Jueces de otro modelo que el que escribe.** Si escribís vos, no juzgues vos. Usá agentes de otro modelo, de tipo Explore para que no carguen reglas de proyecto, cada uno con solo su archivo.
- **Ciego.** `arma_jurado.py armar` arma los archivos y la clave. Antes de lanzar, comprobá que ningún archivo del jurado delate el brazo (rutas, el nombre de la skill, vocabulario del procedimiento).
- **No decodifiques veredictos sueltos.** Guardá cada uno tal como llega y corré `arma_jurado.py puntuar` cuando estén todos. Confirmá de qué juez es cada veredicto por la notificación de la tarea antes de nombrar el archivo. Un nombre equivocado invierte la clave sin avisar.
- **Informe.** Un archivo nuevo `referencias\piloto_<fecha>.md`, con el resultado, sus causas, las explicaciones que no se descartaron y los defectos de la prueba.

### 4. Cuándo llamar a Gabriel

- Si el piloto nuevo da «mejora», se le llevan el informe y tres o cuatro pares para que lea él. Su veredicto es el que vale. El de los jueces es un piso.
- Si después de dos vueltas de corregir y probar no pasa, se le lleva el informe con la alternativa de dejar el catálogo y los scripts como material de consulta, sin presentarlos como una skill que mejora textos.
- No se instala la skill en `~\.claude\skills\`, no se mergea el PR y no se etiqueta nada sin su OK explícito.

## Cómo trabajar con Gabriel

- Habla español rioplatense. Se le contesta en español.
- **Prosa.** Sobria y directa. Sin guiones largos, sin punto y coma, sin dos puntos en prosa expositiva. Vale para todo lo que escribas en el repo. Sus preferencias están en `referencias\indicaciones_gabriel.md`, y cada indicación nueva suya se agrega ahí en el mismo turno, con fecha y porqué.
- **Autoría.** Los commits y los PR llevan solo su autoría. Nunca una firma de IA, ni `Co-Authored-By`, ni «Generated with».
- **Una sola versión.** Se le entrega el resultado definitivo, no opciones para elegir.
- **Leer antes de entregar.** Leé vos mismo, entero y con espíritu crítico, todo lo que entregues. El informe de un subagente no reemplaza esa lectura.
- **Cada resultado con su causa.** Ningún número va solo. Va con qué lo produjo, las explicaciones que no se descartaron y la prueba que las separaría.
- **Nada de memoria.** Un número se cita desde el archivo que lo calcula.
- **El gasto importa.** Gabriel cambió de modelo porque la sesión anterior gastó cerca de dos millones de tokens. Decile el costo antes de lanzar agentes. Como referencia, en el piloto de hoy cada agente que escribió tres textos con la skill gastó de 130 a 170 mil tokens, cada uno sin skill unos 60 mil y cada juez unos 70 mil.
- **Sin repos nuevos** sin su OK.

## Trampas que ya costaron tiempo

- En esta máquina, un heredoc de bash con apóstrofos o tildes se rompe. Los scripts se escriben con la herramienta de archivos y después se corren.
- `python -I` ignora `PYTHONIOENCODING`. El script tiene que hacer `sys.stdout.reconfigure(encoding="utf-8")`.
- El PDF de la guía de Agesic baja vacío por línea de comandos. Sus secciones se leen bien como páginas. No se cambia la identificación del cliente para saltear el bloqueo de un sitio.
- La versión inglesa de la guía de la Comisión Europea no se extrae de forma verificable. Quedó afuera a propósito.
- La extracción de reglas la hicieron subagentes, uno por fuente, con `construccion\BRIEF_extraccion.md`. No hace falta repetirla.
- No se le pide a un escritor de Fable 5.2 que guarde sus notas de trabajo o su proceso en un archivo. El 17 de noviembre el filtro de seguridad cortó a los cuatro que lo hacían, con el detalle `reasoning_extraction`, y la tanda se repitió.

## Preguntas abiertas para Gabriel

1. Si su regla de puntuación (sin guion largo, sin punto y coma, sin dos puntos) rige también cuando escribe en inglés. [RESUELTO 2026-11-12. Rige en los dos idiomas.]
2. Si un error de contenido del original se puede corregir avisando, o solo se avisa. [RESUELTO 2026-11-12. Se corrige y se avisa, salvo en un texto que obliga.]
3. Si quiere la prueba de escribir el procedimiento en inglés contra escribirlo en español. Se le ofreció y no contestó. [CERRADA 2026-11-19 sin hacerse, porque la skill se cerró.]
4. Cuándo lanzar el piloto nuevo. El 12 de noviembre dijo «todavía no» y después «comienza». [RESUELTO 2026-11-12. Corrió y dio incierto.]
5. Qué hace la skill cuando el lector pregunta por una parte de un texto que obliga. Se le propuso contestar esa parte con todas sus condiciones y nombrar en una línea lo que el original regula además. [RESUELTO 2026-11-17. Eligió la propuesta, ya en `SKILL.md`.]
6. Su lectura a ciegas de tres o cuatro pares del piloto del 12 de noviembre. [REEMPLAZADA 2026-11-17 por la pregunta 8.]
7. El piloto 3, segunda y última vuelta. El 17 de noviembre pidió lanzarlo a la noche. Cuesta unos 1,25 millones de tokens en agentes. Los casos y los pedidos se dejan armados antes, en `_piloto/20261117/`. [RESUELTO 2026-11-17. Lo lanzó esa tarde y dio mejora.]
8. Antes de su lectura, el 17 de noviembre pidió juzgar el piloto 3 con ChatGPT, de otra empresa, sobre `pruebas/piloto_20261117/jurado/para_chatgpt.md`. Su veredicto va a `jurado/veredicto_chatgpt.json` y se decodifica con la clave `chatgpt`. `para_gabriel.md` tiene otro orden para que la respuesta de ChatGPT no lo condicione. [HECHO 2026-11-17. ChatGPT, con GPT-6 Astra en Extra High, prefirió la skill en 9 casos, el base en 2 y empató 1. Detalle en el informe del piloto 3, «Un juez de otra empresa».] Después, su lectura a ciegas de cuatro pares del piloto 3. Se eligieron los casos de los que no se le contó nada en el chat, porque de `es_ley`, `es_decreto`, `es_tecnico`, `es_informe`, `en_legal`, `en_admin` y `en_report` se le describió la versión con skill. Son tres redacciones y una sola revisión (`es_correo`, `es_instrucciones`, `en_technical` y `en_instructions`, en `pruebas/piloto_20261117/jurado/para_gabriel.md`). De ella depende instalar la skill y mergear el PR. [HECHO 2026-11-17. Prefirió la skill en `es_instrucciones`, el base en `es_correo` y `en_technical`, y empató `en_instructions` porque el base «es mucho más conciso». No confirma la mejora. Se le pidió el motivo de `es_correo` y `en_technical`. Lo dio el mismo día. En los dos lo decidió el comienzo, y quedó como indicación suya y en el paso «La respuesta» de `SKILL.md`.]
10. Si se hace una tercera vuelta, con los cambios del 17 de noviembre y cuatro casos nuevos juzgados solo por él, por unos 250 mil tokens y unos diez minutos suyos. `CONTINUAR` fijaba dos vueltas. La alternativa es dejar el catálogo y los scripts como material de consulta. [RESUELTO 2026-11-17. Dijo «Si dale, hagamoslo». Corrió como piloto 4 y empató los cuatro casos.]
9. Si se aplican las cuatro propuestas del informe del piloto 3. La tercera y la cuarta son suyas, porque tocan la regla del conocimiento propio. La tercera es si un texto que obliga puede dar una fecha que la fuente deja abierta y el conocimiento general cierra. La cuarta es si un dato que no está en la fuente va marcado como tal en el texto o no va. [RESUELTO 2026-11-17 en parte. La 1, la 2 y la 4 entraron en `90f93d7` con su OK a la vuelta extra. La 3 quedó sin aplicar.]
