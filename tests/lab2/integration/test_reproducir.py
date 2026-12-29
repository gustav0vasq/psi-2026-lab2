from psi_lab.lab2.reproducir import main


def test_reproducir_sintetico_termina_sin_datos(tmp_path):
    assert main(["--sintetico", "-d", str(tmp_path / "no_existe"), "-o", str(tmp_path)]) == 0
