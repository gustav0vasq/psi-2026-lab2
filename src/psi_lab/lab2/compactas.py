"""Deteccion y medicion de fuentes compactas."""


def extraer_compactas(imagen, haz, haz_primario, sigma, excluir=None):
    """Devuelve (compactas, residuo).
    compactas: arreglo float (N, 3) con columnas y, x, flujo intrinseco,
    ordenado por flujo decreciente. Sin fuentes, forma (0, 3).
    residuo: imagen tras restar el haz de cada fuente encontrada.
    sigma: ruido de la imagen, en sus mismas unidades.
    excluir: mascara booleana de zonas donde no buscar, o None.
    """
    raise NotImplementedError
