"""Ruido robusto y umbral (Tarea 3)."""


def sigma_mad(img, mascara=None):
    """1.4826 * mediana(|x - mediana(x)|).
    Si mascara es un arreglo booleano, solo entran los pixeles True.
    El factor 1.4826 deja el estimador en la escala de sigma para ruido normal.
    """
    raise NotImplementedError


def umbral_otsu(img):
    """Umbral de Otsu: el que maximiza la varianza entre clases del histograma.
    """
    raise NotImplementedError


def binarizar(img, umbral):
    """Devuelve img >= umbral, booleano.
    """
    raise NotImplementedError
