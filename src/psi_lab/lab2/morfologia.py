"""Bordes y morfologia (Tarea 5)."""


def sobel(img):
    """Magnitud y angulo (radianes, atan2) del gradiente.
    Gx = [[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]
    Gy = [[-1, -2, -1], [0, 0, 0], [1, 2, 1]]
    """
    raise NotImplementedError


def elemento_disco(radio):
    """Disco booleano, distancia euclidiana <= radio.
    """
    raise NotImplementedError


def erosion(mascara, ee):
    """Morfologia binaria. mascara y ee booleanos. ee es el elemento estructurante.
    """
    raise NotImplementedError


def dilatacion(mascara, ee):
    """Morfologia binaria. mascara y ee booleanos. ee es el elemento estructurante.
    """
    raise NotImplementedError


def apertura(mascara, ee):
    """Morfologia binaria. mascara y ee booleanos. ee es el elemento estructurante.
    """
    raise NotImplementedError


def cierre(mascara, ee):
    """Morfologia binaria. mascara y ee booleanos. ee es el elemento estructurante.
    """
    raise NotImplementedError
