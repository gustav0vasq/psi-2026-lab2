"""Transformada de Hough para rectas (Tarea 5)."""

import numpy as np


def hough(mascara, n_angulos=180):
    """theta en [0, pi), rho = x*cos(theta) + y*sin(theta),
    con rho en [-d, d] y d la diagonal de la mascara.
    Devuelve (acumulador, rhos, angulos).
    acumulador tiene forma (len(rhos) - 1, n_angulos): un bin de rho por cada par de
    rhos consecutivos.
    theta es el angulo de la normal a la recta, no el de su direccion.

    mascara: arreglo booleano 2D; cada pixel True vota una vez por angulo, con x la columna
    e y la fila, en pixeles.
    acumulador: enteros, [i, j] cuenta los pixeles con rho en el bin i para angulos[j].
    rhos: bordes de los bins, en pixeles, de -d a d con d = hypot(alto, ancho). Los bins miden
    algo menos de 1 px y son un numero impar, asi rho = 0 queda al centro de uno.
    angulos: n_angulos valores en radianes, de 0 a pi sin incluirlo.
    """
    mascara = np.asarray(mascara, dtype=bool)
    d = np.hypot(*mascara.shape)
    n_rhos = 2 * int(np.ceil(d)) + 1
    rhos = np.linspace(-d, d, n_rhos + 1)
    angulos = np.arange(n_angulos) * np.pi / n_angulos

    y, x = np.nonzero(mascara)
    acumulador = np.zeros((n_rhos, n_angulos), dtype=np.int64)
    # Un angulo por vuelta: la memoria no crece con n_angulos
    for j, theta in enumerate(angulos):
        rho = x * np.cos(theta) + y * np.sin(theta)
        acumulador[:, j] = np.histogram(rho, bins=rhos)[0]
    return acumulador, rhos, angulos
