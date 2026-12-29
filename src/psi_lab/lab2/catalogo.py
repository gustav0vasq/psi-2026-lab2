"""Caso aplicado: catalogo de un campo de radio."""


def inyectar(imagen, haz, haz_primario, y, x, flujo):
    """Devuelve una copia de `imagen` con una fuente puntual agregada.
    flujo es intrinseco. El pico agregado, si el haz cabe en la imagen,
    es flujo * P en (y, x). No modifica `imagen`.
    """
    raise NotImplementedError


def catalogo(imagen, haz, haz_primario):
    """Devuelve (compactas, mascara).
    compactas: arreglo float (N, 3) con columnas y, x, flujo intrinseco,
    ordenado por flujo decreciente. N puede ser 0, y entonces la forma es (0, 3).
    mascara: booleano, misma forma que imagen, True en la emision extendida.
    Coordenadas en pixeles, eje 0 = y, eje 1 = x.
    """
    raise NotImplementedError
