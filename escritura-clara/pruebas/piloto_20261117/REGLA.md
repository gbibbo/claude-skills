# Piloto 3 de escritura-clara · regla fijada antes de ver resultados

Copiada el 17 de noviembre de 2026 de la del piloto del 11 de noviembre, sin cambios en el diseño ni en la regla de decisión, antes de que existiera ninguna salida de este piloto. Es la segunda y última vuelta de corregir y probar que fija `CONTINUAR.md`. Los casos son doce nuevos (`casos.json`). En los seis de revisión el lector pregunta por una parte del texto. La skill que se prueba es el commit `a0d4725` de `gbibbo/claude-skills`, copiada a una carpeta aparte sin `pruebas/`, `construccion/` ni `CONTINUAR.md`. Cambio de procedimiento respecto del piloto 2, que no toca la regla. Cada escritor guarda en su propia carpeta (`escritores/<brazo>_<grupo>/`), porque en el piloto 2 dos escritores del mismo brazo alcanzaron con un grep archivos de otro.

Cambio del 17 de noviembre, antes de que existiera ninguna salida del brazo skill y sin cambiar la regla de decisión. El filtro de seguridad de Fable 5.2 cortó a los cuatro escritores del brazo skill con el detalle `reasoning_extraction`, y a ninguno del brazo base. El brazo skill era el único al que se le pedía guardar notas de trabajo. La skill que se prueba pasa a ser el commit `2a8dc2a`, que difiere de `a0d4725` solo en que el proceso no se guarda en archivos aparte, y el pedido del brazo skill deja de pedir notas de trabajo. Los pedidos del brazo base no cambiaron y sus doce textos son los de la primera tanda.

Lo que sigue es la regla del 11 de noviembre, textual.

---

# Piloto de escritura-clara · regla fijada antes de ver resultados

Escrita el 11 de noviembre de 2026, antes de que existiera ninguna salida del brazo con skill y antes de leer ninguna salida del brazo base.

## Qué se compara

Doce casos (`casos.json`), seis en español y seis en inglés. Seis son revisiones de textos reales (legal, administrativo y técnico en cada idioma) y seis son redacciones a partir de notas (correo, informe e instrucciones en cada idioma).

- **Brazo base.** Un agente sin contexto recibe el pedido como lo haría un usuario (reescribí esto para tal lector, o escribí esto con estas notas).
- **Brazo skill.** Un agente sin contexto recibe el mismo pedido y además la indicación de cargar la skill desde su carpeta.

Los dos brazos usan el mismo tipo de agente y el mismo modelo, agrupados igual (tres casos por agente). Los dos cargan las reglas del proyecto desde el que se lanzan, que incluyen las reglas de prosa de Gabriel. La diferencia medida es lo que agrega la skill sobre eso.

## Quién juzga

1. Dos jueces automáticos por idioma, de otro modelo que el que escribe (opus) y sin las reglas del proyecto (agente Explore). Cada uno ve, por caso, el original o las notas, el lector, y las dos versiones como A y B en orden sorteado con semilla fija. No sabe qué es cada una ni que hay una skill.
2. ChatGPT, con el mismo archivo ciego, que pega Gabriel.
3. Gabriel, sobre los pares que quiera leer. Su veredicto es el ancla. Si contradice a los jueces automáticos, vale el suyo y se revisa el jurado.

## Qué mide cada juez, por separado

- **Fidelidad.** Lista de errores de cada versión frente al original o las notas. Dato cambiado, dato que falta, dato agregado, relación cambiada (quién hace qué, obligación o permiso, condición, causa, orden, alcance). Cada error se marca grave si el lector haría otra cosa o entendería otra cosa por culpa de él, y leve si no.
- **Claridad**, de 1 a 5. Si ese lector lo entiende en una lectura.
- **Concisión**, de 1 a 5. Si no hay palabras ni contenido que ese lector no necesite. Más corto no es mejor por sí mismo.
- **Adecuación al lector**, de 1 a 5. Si responde lo que ese lector vino a buscar, en su vocabulario y con lo que necesita para actuar.
- **Preferencia.** A, B o empate, con una oración de motivo.

En los seis casos de revisión corre además `scripts/fidelidad.py` sobre las dos versiones.

## Regla de decisión

- **Veto.** Una versión con un error grave de fidelidad que marquen los dos jueces pierde ese caso, sin importar el resto.
- **Un caso lo gana un brazo** si los dos jueces lo prefieren, o uno lo prefiere y el otro empata, y no tiene veto. Si los jueces se contradicen es empate.
- **La skill mejora** si gana al menos cuatro casos más de los que pierde, no pierde más de los que gana en ninguno de los dos idiomas ni en ninguno de los dos modos, y no suma más errores graves de fidelidad que el brazo base.
- **La skill no mejora** si la diferencia entre ganados y perdidos es de uno o menos, o si suma más errores graves que el base.
- Entre los dos, el resultado es **incierto** y se dice así.

En cualquiera de los tres casos se informa por qué, con los motivos de los jueces, y qué se cambia en la skill. El piloto es un piso. Doce casos y dos jueces del mismo fabricante no prueban que la skill sirva. Prueban que no empeora y dónde mirar.
