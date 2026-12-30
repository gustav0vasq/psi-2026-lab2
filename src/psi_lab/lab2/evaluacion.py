"""Evaluacion del catalogo contra una verdad conocida."""


def evaluar(compactas, mascara, verdad):
    """Comprueba las condiciones 1 a 3 del resultado esperado.
    compactas: arreglo float (N, 3) con columnas y, x, flujo intrinseco.
    mascara: booleano 2D, True en la emision extendida.
    verdad: descripcion del campo sintetico (ver `sinteticos`).
    Devuelve un diccionario con el resultado de cada condicion.
    """
    raise NotImplementedError
