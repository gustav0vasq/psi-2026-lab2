"""Bordes y morfologia (Tarea 5)."""

import numpy as np


def sobel(img):
    """Magnitud y angulo (radianes, atan2) del gradiente.
    Gx = [[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]
    Gy = [[-1, -2, -1], [0, 0, 0], [1, 2, 1]]

    Los nucleos se aplican sin voltear: Gx > 0 si img crece con x, Gy > 0 si crece con y.
    El angulo es atan2(Gy, Gx), en [-pi, pi]. Borde reflejado.
    Devuelve (magnitud, angulo), dos arreglos float con la forma de img.
    """
    p = np.pad(np.asarray(img, dtype=float), 1, mode="reflect")
    dx = p[:, 2:] - p[:, :-2]
    dy = p[2:, :] - p[:-2, :]
    gx = dx[:-2] + 2 * dx[1:-1] + dx[2:]
    gy = dy[:, :-2] + 2 * dy[:, 1:-1] + dy[:, 2:]
    return np.hypot(gx, gy), np.arctan2(gy, gx)


def elemento_disco(radio):
    """Disco booleano, distancia euclidiana <= radio.
    Forma (2r + 1, 2r + 1) con r = floor(radio), centrado. radio en pixeles, puede ser fraccionario.
    """
    if radio < 0:
        raise ValueError("radio debe ser >= 0")
    r = int(np.floor(radio))
    y, x = np.ogrid[-r : r + 1, -r : r + 1]
    return y**2 + x**2 <= radio**2


def _vecinos(mascara, ee, fuera, signo):
    """Genera, por cada pixel activo b de ee, la mascara leida en z + signo * b.
    El origen de ee es su centro (forma // 2). Fuera de la imagen vale `fuera`.
    """
    mascara = np.asarray(mascara, dtype=bool)
    ee = np.asarray(ee, dtype=bool)
    alto, ancho = mascara.shape
    my, mx = ee.shape
    p = np.pad(mascara, ((my, my), (mx, mx)), constant_values=fuera)
    for by, bx in np.argwhere(ee) - (my // 2, mx // 2):
        y0, x0 = my + signo * by, mx + signo * bx
        yield p[y0 : y0 + alto, x0 : x0 + ancho]


def erosion(mascara, ee):
    """Morfologia binaria. mascara y ee booleanos. ee es el elemento estructurante.
    True donde ee, centrado en el pixel, cabe en la mascara. Fuera de la imagen se supone True:
    asi el borde no erosiona y `cierre` siempre contiene a la mascara.
    """
    salida = np.ones(np.shape(mascara), dtype=bool)
    for vecino in _vecinos(mascara, ee, fuera=True, signo=1):
        salida &= vecino
    return salida


def dilatacion(mascara, ee):
    """Morfologia binaria. mascara y ee booleanos. ee es el elemento estructurante.
    Union de ee centrado en cada pixel True. Fuera de la imagen se supone False.
    """
    salida = np.zeros(np.shape(mascara), dtype=bool)
    for vecino in _vecinos(mascara, ee, fuera=False, signo=-1):
        salida |= vecino
    return salida


def apertura(mascara, ee):
    """Morfologia binaria. mascara y ee booleanos. ee es el elemento estructurante.
    Erosion y luego dilatacion: borra las zonas donde ee no cabe. Contenida en la mascara.
    """
    return dilatacion(erosion(mascara, ee), ee)


def cierre(mascara, ee):
    """Morfologia binaria. mascara y ee booleanos. ee es el elemento estructurante.
    Dilatacion y luego erosion: rellena huecos donde ee no cabe. Contiene a la mascara.
    """
    return erosion(dilatacion(mascara, ee), ee)
