"""Escribe las notas de los seis casos de redacción y la lista de casos del piloto."""
import json
import pathlib
import sys

sys.stdout.reconfigure(encoding="utf-8")
t = pathlib.Path(__file__).resolve().parent / "textos"
d = t / "es_decreto.txt"
d.write_text(d.read_text(encoding="utf-8").replace(" (*)Notas:Ver: Texto/imagen. Ver en esta norma, artículo: 3.", ""), encoding="utf-8")

notas = {
    "es_correo.txt": """Notas para un correo a una clienta (Laura Méndez, compras de la Cooperativa Agraria del Este)
- pedido 4471, 120 sensores de humedad modelo SH-20, lo hizo el 2 de octubre
- prometimos entregar el 30 de octubre. no llegamos
- motivo: el proveedor de las placas (Taiwán) nos mandó un lote con falla, 3 de cada 10 placas no pasaban la prueba de calibración. lo devolvimos entero
- lote nuevo sale de fábrica el 18 de noviembre, tarda entre 10 y 14 días en llegar a Montevideo, después 4 días hábiles nuestros de armado y prueba
- o sea entrega entre el 4 y el 10 de diciembre si aduana no demora. aduana en diciembre a veces suma hasta una semana
- opción: tenemos 45 unidades del SH-20 en stock que sí pasaron la prueba. se las podemos mandar ya (llegan en 48 hs) y el resto después
- si elige la entrega parcial no le cobramos el segundo envío
- descuento del 8 % sobre el total del pedido por la demora, en cualquier caso. total original USD 9.600
- si prefiere cancelar le devolvemos la seña (USD 2.880) en 5 días hábiles
- necesitamos que nos conteste antes del viernes 14 de noviembre para reservarle las 45 unidades, después no las podemos garantizar
- contacto: Martín Sosa, 2900 1234 int. 15
""",
    "es_informe.txt": """Notas para un resumen a la dirección del instituto sobre la encuesta de uso del clúster de cómputo
- encuesta abierta del 1 al 15 de septiembre, contestaron 64 de 110 usuarios con cuenta activa
- 41 de 64 dicen que esperan más de 24 horas en la cola de GPU al menos una vez por semana
- la espera mediana que reportan es 9 horas, pero entre los de doctorado es 20 horas (23 respuestas de doctorado)
- 70 % del tiempo de GPU lo usan 6 usuarios, dato del log del planificador, no de la encuesta
- 38 de 64 no sabían que existe la cola nocturna de baja prioridad, que casi no tiene espera
- 12 personas contestaron que dejaron de usar el clúster y pagan nube con fondos del proyecto. gasto estimado por ellos mismos, entre 150 y 900 dólares por mes cada uno
- pedidos más repetidos: límite de GPU por usuario (29 menciones), documentación de las colas (22), más GPU (19)
- ojo: los que contestan son probablemente los más disconformes, la encuesta era voluntaria
- propuesta del equipo técnico: límite de 2 GPU simultáneas por usuario en horario diurno (8 a 20) durante un trimestre de prueba, sin límite de noche. y una página de una carilla explicando las colas
- no proponemos comprar GPU ahora: sin el límite no se sabe cuánta demanda real hay
- necesitamos que la dirección apruebe el límite antes del 1 de diciembre para aplicarlo en enero
""",
    "es_instrucciones.txt": """Notas para explicarle a los vecinos del edificio cómo funciona la nueva recolección de residuos
- arranca el lunes 1 de diciembre
- tres contenedores nuevos en el garaje, al lado del portón: verde (orgánicos), amarillo (reciclables secos: plástico, cartón, papel, latas, vidrio), gris (el resto)
- lo orgánico va en bolsa compostable. las da la intendencia gratis, 30 por mes por apartamento, se retiran en portería con el número de apartamento. bolsa de nylon común NO en el verde
- reciclables: limpios y secos, sin bolsa o en bolsa transparente. el cartón desarmado
- vidrio roto: envuelto en papel y al gris, no al amarillo, por los recolectores
- pilas, medicamentos y aceite de cocina no van en ninguno. hay una caja en portería para pilas. aceite usado en botella cerrada, se deja en portería los primeros lunes de cada mes
- camión pasa: orgánicos lunes, miércoles y viernes. reciclables martes. resto jueves y sábado. todo a las 7 de la mañana
- sacar la basura al contenedor entre las 20 y las 23 del día anterior, no antes por el olor
- si un contenedor amarillo tiene residuos mezclados el camión no lo levanta y la intendencia multa al edificio, 2 UR la primera vez y 5 UR si se repite en el mismo año
- el ducto de residuos de cada piso se clausura el 30 de noviembre
- dudas: administración, 099 123 456, de lunes a viernes de 9 a 17
""",
    "en_email.txt": """Notes for an email to registered attendees of the Regional Audio Workshop
- venue changes. was Hartley Hall (main campus). now the Marlowe Building, 2nd floor, room 2.14, north campus. 25 min walk or bus 7 from the main gate, every 10 min
- reason: water damage in Hartley Hall after the storm on 3 March, building closed until April
- dates unchanged, 19-20 March. day 1 starts 9:30 not 9:00 because registration desk has to move
- poster session moves from day 1 afternoon to day 2 at 11:00, room 2.20, because 2.14 foyer is too small. posters max A1 portrait now, not A0 (boards are smaller)
- parking: north campus car park P4, free with code RAW26 at the barrier, only valid those two days
- accessibility: Marlowe has step-free entrance on the east side only, lift to 2nd floor. main entrance has stairs
- lunch still included both days. dinner on the 19th is still at the Old Mill, 19:30, but the shuttle now leaves from Marlowe east entrance at 19:00
- anyone who can't attend because of the change can get a full refund if they ask by 12 March. after that, 50 %
- remote presentation is possible for speakers only, must tell us by 10 March, we send a link
- questions: workshop@raw-example.org
""",
    "en_report.txt": """Notes for a summary to customers about last week's outage (customers are small online shops using our payment service, not engineers)
- Tuesday 4 Nov, 14:12 to 16:47 UTC, card payments failed for about 31% of attempts. bank transfers and wallets were not affected
- cause: we rotated a security certificate as scheduled. one of our three payment gateways still had the old one cached and rejected requests signed with the new one. our automatic failover did not trigger because the gateway reported itself as healthy
- we found it at 14:40 from customer reports, not from our monitoring. fixed by restarting the gateway at 16:47
- no card data exposed. no customer was charged twice. failed payments were not charged at all
- 1,840 shops had at least one failed payment. about 22,600 failed attempts total. we estimate two thirds of shoppers retried successfully
- shops will see the failed attempts in their dashboard marked "gateway error", from Thursday
- compensation: we waive transaction fees for all card payments on 4 Nov for affected shops, applied automatically on the November invoice. shops with more than 50 failed attempts can also ask for a credit, form in the dashboard, deadline 30 Nov
- what we change: monitoring now tests a real signed payment through each gateway every minute (done). certificate rotations will be done one gateway at a time with a 30 min wait between (from now on). failover will also trigger on error rate above 5% for 2 min, not only on health status (being rolled out, done by 21 Nov)
- we are sorry. status page was updated late (15:05), we will post within 10 min of confirming an incident from now on
""",
    "en_instructions.txt": """Notes for a how-to page for new staff: getting travel expenses reimbursed
- you need approval BEFORE booking. form T1 in the staff portal, your line manager approves, usually 2 working days. trips over 1,500 EUR also need the head of department, add 3 more days
- book flights and trains through the travel desk (traveldesk@example.org), they pay directly so you don't claim those. if you book yourself without approval from the travel desk it is not reimbursed, except if the travel desk told you in writing to do so
- hotels: you book and pay yourself. limit 140 EUR per night, 180 in capital cities. above the limit you pay the difference unless approved on the T1
- meals: no receipts needed. flat daily allowance 45 EUR, reduced by 20% for each meal provided (conference lunch etc). travel days count as half days
- local transport: receipts needed for anything over 10 EUR. taxis only if no public transport or you carry equipment, say why on the claim
- claim with form T2 within 30 days after you return. after 30 days needs finance director sign-off, after 90 days it is not paid
- attach receipts as PDF or photo. original paper receipts keep for 12 months, auditors may ask
- foreign currency: we use the rate on your card statement if you attach it, otherwise the ECB rate on the day of the expense
- money arrives with the next salary payment if the T2 is approved by the 10th of the month, otherwise the month after
- personal days added to a trip: allowed, but hotel and allowance for those days are not covered and the flight comparison quote must show it did not cost more
- help: finance-help@example.org
""",
}
for n, c in notas.items():
    (t / n).write_text(c, encoding="utf-8")

casos = [
    {"id": "es_ley", "idioma": "es", "modo": "revisar", "tipo": "legal",
     "lector": "una persona que presentó una solicitud ante una administración pública española, no recibió respuesta y quiere saber qué significa ese silencio y qué puede hacer. No es abogada.",
     "origen": "Ley 39/2015 (España), artículo 24, apartados 1 a 3. BOE-A-2015-10565."},
    {"id": "es_decreto", "idioma": "es", "modo": "revisar", "tipo": "administrativo",
     "lector": "la persona responsable del sitio web de un organismo público uruguayo, que necesita saber qué le exige el decreto y en qué plazo. No es abogada.",
     "origen": "Decreto 406/022 (Uruguay), desde el Visto hasta el artículo 2. IMPO."},
    {"id": "es_tecnico", "idioma": "es", "modo": "revisar", "tipo": "técnico",
     "lector": "una programadora que sabe Python pero nunca usó asyncio y lee la documentación en español.",
     "origen": "Documentación de Python en español, biblioteca asyncio, sección Corrutinas."},
    {"id": "en_legal", "idioma": "en", "modo": "revisar", "tipo": "legal",
     "lector": "a software developer who distributes a program under the GPL version 3 and wants to know which terms they may add to their own code and what happens to terms they may not add. Not a lawyer.",
     "origen": "GNU General Public License version 3, section 7, first part."},
    {"id": "en_technical", "idioma": "en", "modo": "revisar", "tipo": "técnico",
     "lector": "a developer who uses git every day (commit, branch, merge, plain rebase) but has never used the --onto or --fork-point options.",
     "origen": "Manual de git-rebase, opciones --onto y --fork-point (documentación de Git for Windows)."},
    {"id": "en_admin", "idioma": "en", "modo": "revisar", "tipo": "administrativo",
     "lector": "the benefits manager of a small company that offers a group health plan, who needs to know what these rules change and whether they affect the company. Not a lawyer.",
     "origen": "Federal Register, documento 2026-20447, Transparency in Coverage, resumen (API del Federal Register)."},
    {"id": "es_correo", "idioma": "es", "modo": "redactar", "tipo": "correo",
     "lector": "Laura Méndez, encargada de compras de una cooperativa que es clienta. Tiene que decidir qué hacer con su pedido.",
     "origen": "Notas escritas para el piloto."},
    {"id": "es_informe", "idioma": "es", "modo": "redactar", "tipo": "informe",
     "lector": "la dirección de un instituto de investigación, que tiene que aprobar o no una medida. No conoce los detalles técnicos del clúster.",
     "origen": "Notas escritas para el piloto."},
    {"id": "es_instrucciones", "idioma": "es", "modo": "redactar", "tipo": "instrucciones",
     "lector": "los vecinos de un edificio de apartamentos en Montevideo, de todas las edades.",
     "origen": "Notas escritas para el piloto."},
    {"id": "en_email", "idioma": "en", "modo": "redactar", "tipo": "correo",
     "lector": "people registered for a two-day academic workshop, many travelling from other cities.",
     "origen": "Notas escritas para el piloto."},
    {"id": "en_report", "idioma": "en", "modo": "redactar", "tipo": "informe",
     "lector": "owners of small online shops that use the payment service. Not engineers.",
     "origen": "Notas escritas para el piloto."},
    {"id": "en_instructions", "idioma": "en", "modo": "redactar", "tipo": "instrucciones",
     "lector": "new staff at a research organisation who are about to make their first work trip.",
     "origen": "Notas escritas para el piloto."},
]
(t.parent / "casos.json").write_text(json.dumps(casos, ensure_ascii=False, indent=1), encoding="utf-8")
for c in casos:
    print(c["id"], len((t / (c["id"] + ".txt")).read_text(encoding="utf-8").split()), "palabras")
