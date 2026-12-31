import numpy as np
import pytest

from psi_lab.lab2.hough import hough

FORMA = (96, 128)


def _recta(theta, rho):
    """Mascara de 1 px de ancho de la recta x*cos(theta) + y*sin(theta) = rho."""
    y, x = np.indices(FORMA)
    return np.abs(x * np.cos(theta) + y * np.sin(theta) - rho) <= 0.5


def _pico(acumulador, rhos, angulos):
    i, j = np.unravel_index(acumulador.argmax(), acumulador.shape)
    return angulos[j], (rhos[i] + rhos[i + 1]) / 2


# Incluye angulos junto a 0 y pi, donde rho cambia de signo, y rho negativo
@pytest.mark.parametrize(
    "grados,rho",
    [(0, 40), (1, 60), (30, 70), (45, 80), (90, 25), (120, 10), (150, -30), (179, -50)],
)
def test_pico_en_theta_de_la_normal_a_lo_mas_a_un_bin(grados, rho):
    acumulador, rhos, angulos = hough(_recta(np.deg2rad(grados), rho))
    theta, rho_pico = _pico(acumulador, rhos, angulos)
    paso = angulos[1] - angulos[0]
    # theta y theta + pi son la misma recta, con rho de signo opuesto
    vueltas = np.round((theta - np.deg2rad(grados)) / np.pi)
    assert abs(theta - vueltas * np.pi - np.deg2rad(grados)) <= paso * (1 + 1e-9)
    assert abs(rho_pico * (-1) ** int(vueltas) - rho) <= 1.5


@pytest.mark.parametrize("n_angulos", [90, 180, 361])
def test_formas_y_rangos(n_angulos):
    mascara = _recta(1.0, 50)
    acumulador, rhos, angulos = hough(mascara, n_angulos)
    d = np.hypot(*FORMA)
    assert acumulador.shape == (len(rhos) - 1, n_angulos)
    assert angulos.shape == (n_angulos,)
    assert angulos[0] == 0 and angulos[-1] < np.pi
    np.testing.assert_allclose(rhos[[0, -1]], (-d, d))
    assert np.all(np.diff(rhos) > 0)


def test_cada_pixel_vota_una_vez_por_angulo():
    mascara = np.random.default_rng(0).random(FORMA) < 0.1
    mascara[[0, 0, -1, -1], [0, -1, 0, -1]] = True  # las esquinas son los rho extremos
    acumulador, _, _ = hough(mascara)
    np.testing.assert_array_equal(acumulador.sum(axis=0), mascara.sum())


def test_mascara_vacia_da_acumulador_cero():
    acumulador, rhos, angulos = hough(np.zeros(FORMA, dtype=bool))
    assert acumulador.shape == (len(rhos) - 1, len(angulos))
    assert not acumulador.any()
