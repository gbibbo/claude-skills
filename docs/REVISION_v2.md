# Revisión del v2 de la prueba desde cero

Hecha el 28 de octubre de 2026, leyendo entero el PDF compilado como lo leería un revisor exigente de ICASSP, sin la opinión de Gabriel. Las cinco páginas se leyeron en imagen. La pregunta es si la skill `redactar-articulo` hizo un buen trabajo.

## Veredicto

«La skill hizo bien lo que controla y no controla lo que más pesa. [...] El artículo, en cambio, no se sostiene como aporte.» [REFUTADO 2026-10-28 por Gabriel como criterio de esta prueba. La skill se ocupa de la prosa y el contenido está fijo. Lo que esta revisión no vio es que el comienzo, leído al pie de la letra, no resiste (`referencias/ejemplo_lectura_literal.md` de la skill).] La skill hizo bien lo que controla y no controla lo que más pesa. La estructura y el registro están al nivel de un artículo competente. El artículo, en cambio, no se sostiene como aporte, y la skill lo dejó escribir entero sin preguntar si había artículo. Un revisor lo rechazaría por la sustancia, no por la prosa.

## Lo que funciona

- **Estructura.** Las tres preguntas reaparecen en el trabajo relacionado, el abordaje, los encabezados de resultados y la conclusión. Cada subsección de resultados abre con lo que se esperaría y cierra con su respuesta. La figura y la tabla tienen leyendas con la conclusión primero.
- **Registro, frente al v1.** Ya no define F1 ni AUROC, no dice verdades de la calle y no pone etiquetas de fuerza. La fuerza la dicen verbos como «we conjecture» o «consistent with». En la mayoría de las oraciones suena a un colega.
- **Honestidad.** Dice que el análisis es exploratorio, que el mejor umbral es un techo y que dos detectores se miden con un pipeline que cambia la escala.
- **Conclusión.** Los tres controles finales son concretos y transferibles.

## Lo que un revisor objetaría

1. **No hay aporte que sostenga el artículo.**
   - El resultado central de RQ2 es que el umbral por defecto está mal puesto en tres detectores. Para dos de ellos (Silero VAD y AST) eso sale de errores del pipeline del benchmark, como el mismo artículo admite.
   - Queda E-PANNs, cuyo mejor umbral es 0,05, el más bajo de la grilla después de cero. El óptimo podría estar todavía más abajo, así que no se sabe dónde está.
   - El análisis reusa decisiones guardadas en 21 umbrales, con lo que el AUROC es aproximado y el de Silero VAD casi no se puede medir.
   - Según el README del benchmark, los resultados ya acompañan un artículo de ICASSP 2026 de los mismos autores.
   - Cualquier revisor preguntaría por qué no se corrigió el pipeline y se volvió a medir. La respuesta correcta era no escribir el artículo todavía y decírselo a Gabriel.
2. **Copia la descomposición de ERC-LM y la fuerza.**
   - El título («Ranking, Decision Rule or Definition of Speech?») imita al de ERC-LM.
   - Las tres partes repiten la idea de que el umbral baja la exactitud y deja intacto el AUROC.
   - La introducción dice «The three causes act at successive stages of a clip-level decision», que es falso para la tercera. La definición de la etiqueta pertenece a la evaluación, no al detector.
   - La conclusión repite el error («fail at different stages»). Es una falta de rigor de las que Gabriel marca.
3. **Una inferencia que no se sigue.** El resumen dice que nadie supera el F1 de responder siempre «speech» y que «so aggregate scores hide whether errors arise in the ranking of clips, the threshold or the label's definition». Lo primero muestra que el F1 no informa con esa etiqueta, no que haya tres causas confundidas.
4. **El trabajo relacionado de RQ1 es un catálogo.** Describe cómo funciona cada detector (verosimilitud con mezclas gaussianas, probabilidad de una red), que es material del método. No dice qué se sabía antes sobre cómo ordenan la voz los detectores en audio doméstico.
5. **Párrafos de números.** Varios párrafos de resultados encadenan valores de la tabla («from 0.934 for E-PANNs to 0.985 [0.976, 0.992] for PaSST, and at their best threshold … 83 to 90% … at most 3% …»), y el lector pierde qué afirma cada uno. Repite en el texto valores que ya están en la Tabla 1.
6. **Marcas abiertas en la primera página.** «[TODO: cite the benchmark in third person]» queda en el cuerpo de la introducción y el resumen tiene 176 palabras contra el tope provisorio de 170.

## Por qué pasó, en la skill

- La auditoría del material encuentra fallas, pero ningún paso decide si con esas fallas hay artículo. La sesión siguió de largo hasta el PDF.
- La regla de no copiar del ejemplo habla de oraciones, no de la descomposición ni del título. El ejemplo de ERC-LM es el único modelo de partes que trae la skill.
- La regla de que las partes salen del mecanismo empuja a llamar etapas a cosas que no lo son.
- Nada pide escribir una revisión propia del PDF entero antes de entregar. Yo entregué el v1 y el v2 habiendo mirado una o dos páginas, confiando en un contador que la sesión conocía y en el informe del mismo modelo.

Los cambios a la skill están en el PR que acompaña esta revisión.
