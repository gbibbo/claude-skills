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
