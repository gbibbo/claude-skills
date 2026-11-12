"""Pruebas de scripts/verificar_citas.py. Se corren con python -m pytest -q o con python tests/test_verificar_citas.py."""
import pathlib
import subprocess
import sys
import tempfile

AQUI = pathlib.Path(__file__).resolve().parent
SCRIPT = AQUI.parent / "scripts" / "verificar_citas.py"
sys.path.insert(0, str(SCRIPT.parent))
import verificar_citas as v  # noqa: E402

FUENTE = """

=== guia · pdf-pág 1 ===
Preferir la voz ac-
tiva cuando se sabe
quién realiza la acción.

=== guia · pdf-pág 2 ===
Usar «palabras» de uso COMÚN.
"""


def fuentes():
    d = tempfile.mkdtemp()
    pathlib.Path(d, "guia.txt").write_text(FUENTE, encoding="utf-8")
    return v.carga_fuentes(d)


def test_cita_en_su_tramo():
    f = fuentes()
    assert v.busca(f, "guia", "pdf-pág 1", "preferir la voz ac- tiva cuando se sabe") == ""
    assert v.busca(f, "guia", "pdf-pág 2", 'usar "palabras" de uso común') == ""


def test_cita_en_otro_tramo():
    assert v.busca(fuentes(), "guia", "pdf-pág 2", "cuando se sabe quién realiza la acción") == "pdf-pág 1"


def test_cita_inventada():
    f = fuentes()
    assert v.busca(f, "guia", "pdf-pág 1", "preferir siempre la voz activa") is None
    assert v.busca(f, "otra", "pdf-pág 1", "preferir la voz") is None


def test_el_catalogo_de_la_skill_es_coherente():
    """Cada regla tiene cita y cada cita apunta a una regla y a una fuente del inventario."""
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), "--fuentes", tempfile.mkdtemp()], capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0, r.stdout
    assert "No están los textos de las fuentes" in r.stdout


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
