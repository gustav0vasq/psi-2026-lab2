"""Transformada de Hough para rectas (Tarea 5)."""


def hough(mascara, n_angulos=180):
    """theta en [0, pi), rho = x*cos(theta) + y*sin(theta),
    con rho en [-d, d] y d la diagonal de la mascara.
    Devuelve (acumulador, rhos, angulos).
    acumulador tiene forma (len(rhos) - 1, n_angulos): un bin de rho por cada par de
    rhos consecutivos.
    theta es el angulo de la normal a la recta, no el de su direccion.
    """
    raise NotImplementedError
