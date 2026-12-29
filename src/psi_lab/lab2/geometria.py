"""Geometria e interpolacion (Tarea 4)."""


def desplazar(img, dy, dx, metodo):
    """metodo en {'vecino', 'bilineal'}.
    El contenido se mueve +(dy, dx) pixeles: la salida en (y, x) muestra
    la entrada en (y - dy, x - dx). dy y dx pueden ser fraccionarios.
    Fuera del borde, el valor es 0.
    """
    raise NotImplementedError


def estimar_desplazamiento(referencia, imagen):
    """(dy, dx) tal que el contenido de `imagen` es el de `referencia`
    desplazado en +(dy, dx). Misma convencion que desplazar.
    Precision subpixel.
    """
    raise NotImplementedError
