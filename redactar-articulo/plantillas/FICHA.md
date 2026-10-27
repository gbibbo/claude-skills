# Ficha del artículo

Copiar a `docs/FICHA_articulo.md` del proyecto y completar antes de redactar. La skill `redactar-articulo` es general y todo lo propio de este artículo vive acá. Si un dato falta, se le pregunta a Gabriel antes de escribir.

## Lugar y límites

- Congreso o revista, y su llamado (link).
- Páginas del cuerpo y qué cuenta en ellas (agradecimientos, referencias, apéndice).
- Palabras del resumen.
- Anónimo o no. Si es doble ciego, cómo se cita el trabajo propio.
- Material suplementario permitido o no.
- Fecha de envío.

## El artículo

- Borrador vigente (`paper/<nombre>_v<N>.tex`) y versiones anteriores que se conservan para comparar.
- El objeto de estudio y la pregunta general, en una frase cada uno.
- Las partes (de tres a cuatro), con el mecanismo del que salen y la huella que deja en las medidas un error en cada una.
- Las preguntas de investigación con su rótulo (RQ1 …).
- Esquema y glosario vigentes (`docs/ESQUEMA_v<N>.md`).
- Vocabulario congelado del diseño (nombres preregistrados, hipótesis, métricas) que solo Gabriel puede cambiar.

## Cómo se compila y se controla

- Comando o workflow que compila, y cómo se baja el PDF.
- Control de páginas, por ejemplo `python -I <skill>/scripts/paginas_pdf.py <pdf> "Acknowledg" --hasta 4`.
- Control del glosario, por ejemplo `python -I <skill>/scripts/control_tex.py <tex> --prohibidos …`.
- Dónde se deja el PDF para que Gabriel lo lea.
- Reglas de escritura del proyecto que se suman a las de la skill.

## Lecturas de ejemplo

- Archivo con la lectura incremental de artículos muy citados del mismo lugar. Si no existe, se hace antes del primer borrador (sección «Cómo estudiar artículos de ejemplo» de la skill).
