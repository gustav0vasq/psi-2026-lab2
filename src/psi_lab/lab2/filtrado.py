"""Filtrado espacial (Tarea 2)."""


def convolucion(img, kernel):
    """Convolucion lineal 2D, mismo tamano que img, borde reflejado.
    kernel de tamano impar.
    """
    raise NotImplementedError


def kernel_gaussiano(sigma, n):
    """Nucleo gaussiano n x n, n impar, suma 1.
    """
    raise NotImplementedError


def kernel_promedio(n):
    """Nucleo de promedio n x n, n impar, suma 1.
    """
    raise NotImplementedError


def mediana(img, n):
    """Filtro de mediana con ventana n x n, n impar, borde reflejado.
    """
    raise NotImplementedError
