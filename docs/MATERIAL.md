# Material, de dónde sale cada cifra

Escrito el 3 de noviembre de 2026 antes del esquema, como pide el paso 2 de «Antes de escribir». El contenido está fijo en `CONTENIDO.md`. Acá solo se controla que las cifras que se van a citar salen de las salidas del análisis y qué dicen frente a la respuesta trivial.

## Recálculo

`tools/verificar_cifras.py` toma de `tools/salida/metricas.csv` la tasa de respuestas «speech» de cada detector en cada grupo y en cada uno de los 21 umbrales, y de ahí recalcula el AUROC trapezoidal entre grupos, la BA en 0,5 y en el umbral oráculo, la BA oráculo con la TV positiva, las falsas alarmas por grupo y la parte de ellas que cae en TV.

```
/c/VS/icassp2027workshop/.venv/Scripts/python -I tools/verificar_cifras.py tools/salida/metricas.csv
```

- Coinciden con `informe_partes.txt` y con `paper/figs/tabla.tex` la BA en 0,5 y en el oráculo, el umbral oráculo (0,05 E-PANNs, 0,80 PANNs, 0,15 AST, 0,30 PaSST, 0,55 Silero), la BA oráculo con la TV positiva, el AUROC entre voz en vivo y TV, el AUROC entre TV y fondo, las tasas por grupo y la parte de falsas alarmas en TV (0,99 a 1,00 en los etiquetadores).
- El AUROC entre voz en vivo y fondo coincide salvo en AST (0,954 contra 0,956) y PANNs (0,971 contra 0,972). La diferencia es de la tercera cifra y probablemente sale de cómo se tratan los puntos repetidos de la curva. La tabla es fija y se cita la del análisis.
- El F1 de responder siempre «speech» es 0,806 con 67,5 % de positivos y 0,972 con 94,5 %. El mejor F1 con la TV negativa es el de PaSST, 0,861, que supera al trivial por 0,055. Con la TV positiva el mejor F1 de los etiquetadores es exactamente 0,972, el del trivial.
- El umbral validado entre sesiones y los intervalos salen de `informe_partes.txt` (bootstrap por segmentos), que no se recalculó porque no están los puntajes por remuestreo. Para Silero VAD el umbral validado es 0,55 en las siete sesiones (`umbrales_loso.json`), igual que el oráculo, y por eso su ganancia es la misma que la del oráculo con un intervalo que cruza el cero.

## Frente a la respuesta trivial y al azar

- La BA de la regla trivial y la del azar son 50 % con las dos definiciones. Silero VAD en 0,5 queda exactamente ahí porque responde «speech» en todo fragmento.
- El AUROC del azar es 0,5. Los etiquetadores quedan entre 0,934 y 0,985 entre voz en vivo y fondo, y entre 0,642 y 0,706 entre voz en vivo y TV.
- La tabla tiene una columna que no nombra `CONTENIDO.md` por su sigla. La última es la BA en el oráculo con la TV positiva (`bamax_cmfv`), de 87 a 91 % en los etiquetadores.
- PANNs tiene una BA validada (69,5 %) por debajo de la del umbral por defecto (71,1 %). Está en la tabla y no en las notas. No se comenta en el texto, porque su pérdida en el umbral por defecto es de menos de un punto y no mueve el argumento.

## El WebRTC VAD y la agregación por máximo

Un fragmento de 4 s tiene 400 decisiones de 10 ms. Con cuadros independientes, una tasa de 0,14 % por cuadro da 1 − (1 − 0,0014)^400 ≈ 0,43 por fragmento, del orden del 42 % medido en el fondo.

## La escala de Silero VAD

La logística de 0 es 0,500 y la de 1 es 0,731. Por eso el rango es [0,50, 0,73] y solo los umbrales de 0,55 a 0,70 caen dentro. Las tasas por umbral de `informe_analisis.txt` lo confirman (1,00 hasta 0,50, después 0,56, 0,44, 0,35, 0,25 y 0,00 desde 0,75).
