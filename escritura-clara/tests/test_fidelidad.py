"""Pruebas de scripts/fidelidad.py. Se corren con python -m pytest -q o con python tests/test_fidelidad.py."""
import pathlib
import subprocess
import sys
import tempfile

AQUI = pathlib.Path(__file__).resolve().parent
SCRIPT = AQUI.parent / "scripts" / "fidelidad.py"
sys.path.insert(0, str(SCRIPT.parent))
import fidelidad as f  # noqa: E402


def corre(orig, rev):
    with tempfile.TemporaryDirectory() as d:
        a, b = pathlib.Path(d, "a.txt"), pathlib.Path(d, "b.txt")
        a.write_text(orig, encoding="utf-8")
        b.write_text(rev, encoding="utf-8")
        r = subprocess.run([sys.executable, "-I", str(SCRIPT), str(a), str(b)], capture_output=True, text=True, encoding="utf-8")
        return r.returncode, r.stdout


def test_numeros_equivalentes():
    assert f.normaliza_numero("1.234,50") == f.normaliza_numero("1,234.5") == "1234.5"
    assert f.normaliza_numero("0,036") == f.normaliza_numero("0.036") == "0.036"
    assert f.normaliza_numero("21.340") == "21340"
    assert f.normaliza_numero("30 %") == "30%"
    assert f.normaliza_numero("−0,5") == "-0.5"


def test_reescritura_fiel_pasa():
    o = "Se procederá a la realización de la evaluación de las 12 solicitudes antes del 30 de junio de 2026. No se aceptan envíos por correo."
    r = "Evaluaremos las 12 solicitudes antes del 30 de junio de 2026. No aceptamos envíos por correo."
    cod, sal = corre(o, r)
    assert cod == 0, sal


def test_cifra_cambiada_falla():
    o = "El plazo es de 30 días y la multa es de 1.500 pesos."
    r = "El plazo es de 3 días y la multa es de 1.500 pesos."
    cod, sal = corre(o, r)
    assert cod == 1 and "30" in sal and "cifras" in sal


def test_cita_textual_tocada_falla():
    o = "El artículo dice «el plazo será improrrogable» y no admite excepción."
    r = "El artículo dice «el plazo no se puede prorrogar» y no admite excepción."
    cod, sal = corre(o, r)
    assert cod == 1 and "citas textuales" in sal


def test_negacion_perdida_avisa():
    o = "No se puede presentar la solicitud si no se pagó la tasa."
    r = "Se puede presentar la solicitud si se pagó la tasa."
    cod, sal = corre(o, r)
    assert cod == 0 and "negaciones" in sal and "aviso" in sal


def test_ingles():
    o = "You must not submit the form unless you paid the fee of $40 before 5 May."
    r = "You may submit the form if you paid the fee of $40 before 5 May."
    cod, sal = corre(o, r)
    assert "original en" in sal and "negaciones" in sal and "obligación" in sal


def test_url_y_codigo():
    o = "Corré `python tools/x.py` y mirá https://example.org/a."
    r = "Corré `python tools/y.py` y mirá https://example.org/a."
    cod, sal = corre(o, r)
    assert cod == 1 and "direcciones y código" in sal


# Falsos positivos del piloto del 11 de noviembre de 2026 (referencias/piloto_20261111.md).

def test_numero_de_apartado_en_un_titulo_avisa():
    o = "1. Primera regla del artículo.\n\n2. Segunda regla del artículo."
    r = "Cuándo vale (apartado 1)\n\nPrimera regla del artículo.\n\nCuándo no vale (apartado 2)\n\nSegunda regla del artículo."
    cod, sal = corre(o, r)
    assert cod == 0 and "ítem numerado" in sal, sal


def test_remision_perdida_sigue_fallando():
    # La única omisión real del piloto (es_ley, brazo base) tiene que seguir marcándose.
    o = "1. Debe resolver en la forma del apartado 3 de este artículo.\n\n3. La obligación sigue."
    r = "1. Debe resolver en la forma que se explica más abajo.\n\n3. La obligación sigue."
    cod, sal = corre(o, r)
    assert cod == 1 and "cifras" in sal, sal


def test_numero_en_palabras_es_la_misma_cifra():
    cod, sal = corre("Hay 6 cupos por grupo.", "Hay seis cupos por grupo.")
    assert cod == 0 and "números en palabras" not in sal, sal
    cod, sal = corre("Se refiere el apartado primero del artículo 21.", "Se refiere el apartado 1 del artículo 21.")
    assert cod == 0, sal


def test_bloque_de_codigo_sin_acentos_graves():
    o = "Corré esto.\n\n    git rebase --onto main topicA topicB\n"
    r = "Corré esto.\n\n    git rebase --onto main topicA topicC\n"
    cod, sal = corre(o, r)
    assert cod == 1 and "direcciones y código" in sal, sal
    r2 = "Corré esto.\n\n```\ngit rebase --onto main topicA topicB\n```\n"
    cod, sal = corre(o, r2)
    assert cod == 0, sal


def test_sesion_interactiva_y_comentario_traducido():
    o = ">>> import asyncio\n>>> main()\n\n    await task1\n    # Wait until both tasks are completed\n"
    r = "    >>> import asyncio\n    >>> main()\n\n```\nawait task1\n# Espera a que terminen las dos tareas\n```\n"
    cod, sal = corre(o, r)
    assert cod == 0, sal
    r_mal = "    >>> import asyncio\n    >>> main(1)\n"
    cod, sal = corre(o, r_mal)
    assert cod == 1 and "main(1)" in sal, sal


def test_direccion_con_punto_final():
    o = "Las consultas van a info@example.org."
    r = "Escriba a info@example.org, de lunes a viernes."
    cod, sal = corre(o, r)
    assert cod == 0, sal


def test_escape_de_asciidoc():
    cod, sal = corre('Use "A\\...B" as a shortcut for the merge base.', 'Use "A...B" as a shortcut for the merge base.')
    assert cod == 0, sal


def test_causa_y_nombres_no_son_obligacion():
    e = f.extrae("El atraso se debe a la aduana. Lo firma el Poder Ejecutivo, debido a la ley.", "es")
    assert not e["obligación y permiso"], e["obligación y permiso"]
    e = f.extrae("The travel allowance and the Allowed Amount file. It happens to close before 5 May.", "en")
    assert not e["obligación y permiso"], e["obligación y permiso"]
    e = f.extrae("You may leave. You have to sign. It is allowed.", "en")
    assert sum(e["obligación y permiso"].values()) == 3, e["obligación y permiso"]


def test_palabra_en_mayusculas_no_es_sigla():
    e = f.extrae("NO se aceptan envíos. Lo controla AGESIC. TRANSPLANTING A TOPIC BRANCH WITH ONTO.", "es")
    assert set(e["siglas"]) == {"AGESIC"}, e["siglas"]


def test_cifra_calculada_avisa():
    o = "- pedido de 120 sensores, 45 en stock\n- descuento del 8 % sobre el total de USD 9.600"
    r = "Le mandamos 45 de los 120 sensores ahora y 75 después. Con el 8 % de descuento, el total pasa de USD 9.600 a USD 8.832."
    cod, sal = corre(o, r)
    assert cod == 0 and "75 = 120 - 45" in sal and "8832 = 9600 menos el 8 %" in sal, sal
    # Un año agregado no se toma por una cuenta, aunque 1974 + 36 dé 2010.
    cod, sal = corre("La ley es de 1974 y tiene 36 artículos.", "La ley es de 1974, tiene 36 artículos y se reformó en 2010.")
    assert cod == 1 and "2010" in sal, sal


if __name__ == "__main__":
    fallas = 0
    for n, fn in list(globals().items()):
        if n.startswith("test_"):
            try:
                fn()
            except AssertionError as e:
                fallas += 1
                print("FALLA", n, e)
    print("fallas", fallas)
    sys.exit(1 if fallas else 0)
