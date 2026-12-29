"""Contraste (Tarea 1)."""


def estiramiento(img, modo, gamma=1.0):
    """modo en {'lineal', 'gamma', 'log', 'ecualizacion'}.
    Devuelve una imagen en [0, 1], para visualizar. No es fotometrica: no conserva cocientes de flujo.
    lineal: (img - min) / (max - min).
    gamma: lineal ** gamma.
    log: log1p(img - min) / log1p(max - min). El minimo puede ser negativo.
    ecualizacion: ecualizacion de histograma con 256 bins.
    """
    raise NotImplementedError
