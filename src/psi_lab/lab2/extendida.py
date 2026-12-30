"""Mascara de la emision extendida."""

import numpy as np


def mascara_extendida(imagen, haz, sigma):
    """Devuelve un arreglo booleano, misma forma que imagen, True en la emision extendida.

    Version provisoria: devuelve una mascara vacia.
    """
    return np.zeros(imagen.shape, dtype=bool)
