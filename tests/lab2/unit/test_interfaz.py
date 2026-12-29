"""Las firmas obligatorias del enunciado no pueden cambiar."""

import importlib
import inspect

import pytest

INTERFAZ = {
    "contraste": {"estiramiento": ["img", "modo", "gamma"]},
    "filtrado": {
        "convolucion": ["img", "kernel"],
        "kernel_gaussiano": ["sigma", "n"],
        "kernel_promedio": ["n"],
        "mediana": ["img", "n"],
    },
    "umbral": {
        "sigma_mad": ["img", "mascara"],
        "umbral_otsu": ["img"],
        "binarizar": ["img", "umbral"],
    },
    "geometria": {
        "desplazar": ["img", "dy", "dx", "metodo"],
        "estimar_desplazamiento": ["referencia", "imagen"],
    },
    "morfologia": {
        "sobel": ["img"],
        "elemento_disco": ["radio"],
        "erosion": ["mascara", "ee"],
        "dilatacion": ["mascara", "ee"],
        "apertura": ["mascara", "ee"],
        "cierre": ["mascara", "ee"],
    },
    "hough": {"hough": ["mascara", "n_angulos"]},
    "catalogo": {
        "inyectar": ["imagen", "haz", "haz_primario", "y", "x", "flujo"],
        "catalogo": ["imagen", "haz", "haz_primario"],
    },
    "datos": {"cargar": ["directorio"]},
}
CASOS = [(m, f) for m, funcs in INTERFAZ.items() for f in funcs]


@pytest.mark.parametrize("modulo,funcion", CASOS)
def test_firma(modulo, funcion):
    mod = importlib.import_module(f"psi_lab.lab2.{modulo}")
    esperado = INTERFAZ[modulo][funcion]
    params = list(inspect.signature(getattr(mod, funcion)).parameters)
    assert params[: len(esperado)] == esperado
