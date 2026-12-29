"""Lectura de los FITS del caso aplicado. Los datos no se versionan."""

import os
from pathlib import Path

import numpy as np
from astropy.io import fits

DIR_DATOS = Path(os.environ.get("PSI_DATOS", "data"))

NOMBRES = ("campo_a", "campo_a_ep2", "campo_b", "campo_b_ep2", "haz", "haz_primario")


def cargar(directorio):
    """Lee los seis FITS. Devuelve un diccionario de arreglos float32:
    campo_a, campo_a_ep2, campo_b, campo_b_ep2, haz, haz_primario.
    """
    directorio = Path(directorio)
    faltantes = [f"{n}.fits" for n in NOMBRES if not (directorio / f"{n}.fits").is_file()]
    if faltantes:
        raise FileNotFoundError(f"Faltan en {directorio}: {', '.join(faltantes)}")
    return {
        n: np.asarray(fits.getdata(directorio / f"{n}.fits", ext=0), dtype=np.float32)
        for n in NOMBRES
    }
