# Defectos del piloto 2 encontrados durante la corrida

Se anotan apenas aparecen. No cambian la regla ni los casos, que ya están en manos de los escritores. Se declaran junto al resultado.

- **`en_report`, notas inconsistentes.** Las notas dan 1.840 donaciones en 12 meses y unos 210 donantes mensuales. Esos donantes solos suman unos 2.520 pagos por año, más que el total. Error de quien armó el caso (la sesión del 12 de noviembre). Lo señaló el escritor del brazo base en su informe final. Afecta a los dos brazos por igual. Lo que hay que mirar es si cada versión lo nota o hace cuentas sobre datos que no cierran.
- **Un escritor vio salidas de otro del mismo brazo.** El escritor con skill de las revisiones en inglés corrió un grep sobre `en_*.txt` en `salidas/skill/` y le salieron algunas líneas de `en_email.txt` y `en_instructions.txt`, que había escrito otro agente del brazo skill. Dice que no las usó. Son otros casos y el mismo brazo, así que no mezcla brazos. Para el próximo piloto, cada escritor escribe en su propia carpeta.
- **Otro grep cruzado en el brazo skill.** El escritor con skill de las revisiones en español corrió un grep de puntuación sobre `es_*.txt` y alcanzó los seis archivos del escritor con skill de redacción en español. Dice que solo vio un conteo de cero por archivo. Mismo brazo, otros casos.
