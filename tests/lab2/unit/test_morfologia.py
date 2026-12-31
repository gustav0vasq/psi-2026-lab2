import numpy as np
import pytest

from psi_lab.lab2.morfologia import (
    apertura,
    cierre,
    dilatacion,
    elemento_disco,
    erosion,
    sobel,
)

# Elemento asimetrico: distingue una traslacion de su reflejo
EE_ASIMETRICO = np.array([[0, 0, 0], [0, 1, 1], [0, 0, 1]], dtype=bool)


def _disco(forma, cy, cx, radio):
    y, x = np.indices(forma)
    return (y - cy) ** 2 + (x - cx) ** 2 <= radio**2


def _mascara_aleatoria(semilla=0):
    return np.random.default_rng(semilla).random((30, 41)) < 0.6


def _componentes(img):
    magnitud, angulo = sobel(img)
    return magnitud * np.cos(angulo), magnitud * np.sin(angulo)


def test_escalon_vertical_tiene_gx_mayor_que_gy():
    img = np.zeros((12, 15))
    img[:, 7:] = 1.0
    gx, gy = _componentes(img)
    junto_al_salto = gx[:, 6:8]
    assert np.all(np.abs(junto_al_salto) > np.abs(gy[:, 6:8]))
    assert np.all(junto_al_salto > 0)  # crece hacia +x


def test_sobel_de_una_rampa_apunta_en_la_direccion_de_crecimiento():
    y, x = np.indices((10, 12), dtype=float)
    gx, gy = _componentes(3 * x - 2 * y)
    # La suma de pesos de cada nucleo da 8 veces la pendiente
    np.testing.assert_allclose(gx[1:-1, 1:-1], 8 * 3)
    np.testing.assert_allclose(gy[1:-1, 1:-1], 8 * -2)


def test_sobel_de_imagen_constante_es_cero_incluido_el_borde():
    magnitud, angulo = sobel(np.full((6, 7), 5.0))
    assert magnitud.shape == angulo.shape == (6, 7)
    assert np.all(magnitud == 0)


@pytest.mark.parametrize("radio", [0, 1, 2.5, 4])
def test_elemento_disco_es_simetrico_y_respeta_la_distancia(radio):
    ee = elemento_disco(radio)
    r = ee.shape[0] // 2
    assert ee.dtype == bool
    assert ee.shape == (2 * r + 1, 2 * r + 1)
    np.testing.assert_array_equal(ee, ee[::-1])
    np.testing.assert_array_equal(ee, ee.T)
    distancias = np.hypot(*(np.argwhere(ee) - r).T)
    assert distancias.max() <= radio
    assert ee[r, r]


def test_apertura_contenida_en_la_mascara():
    mascara = _mascara_aleatoria()
    for ee in (elemento_disco(1), EE_ASIMETRICO):
        assert np.all(mascara[apertura(mascara, ee)])


def test_cierre_contiene_a_la_mascara_tambien_en_el_borde():
    mascara = _mascara_aleatoria(1)
    for ee in (elemento_disco(2), EE_ASIMETRICO):
        assert np.all(cierre(mascara, ee)[mascara])


@pytest.mark.parametrize("operacion", [apertura, cierre])
def test_apertura_y_cierre_son_idempotentes(operacion):
    una = operacion(_mascara_aleatoria(2), EE_ASIMETRICO)
    np.testing.assert_array_equal(operacion(una, EE_ASIMETRICO), una)


def test_erosion_de_disco_achica_y_no_traslada():
    mascara = _disco((41, 51), 18, 27, 10)
    chico = erosion(mascara, elemento_disco(3))
    assert 0 < chico.sum() < mascara.sum()
    assert np.all(mascara[chico])
    np.testing.assert_allclose(np.argwhere(chico).mean(axis=0), (18, 27))


def test_dilatar_un_punto_dibuja_el_elemento_en_su_lugar():
    mascara = np.zeros((9, 9), dtype=bool)
    mascara[4, 5] = True
    esperado = np.zeros_like(mascara)
    esperado[3:6, 4:7] = EE_ASIMETRICO
    np.testing.assert_array_equal(dilatacion(mascara, EE_ASIMETRICO), esperado)


def test_apertura_elimina_lo_chico_y_conserva_lo_grande():
    grande = _disco((50, 50), 30, 30, 9)
    chico = _disco((50, 50), 8, 8, 2)
    abierta = apertura(grande | chico, elemento_disco(4))
    assert not np.any(abierta & chico)
    assert abierta[grande].mean() > 0.9


def test_las_operaciones_no_modifican_la_entrada():
    mascara = _mascara_aleatoria(3)
    copia = mascara.copy()
    for operacion in (erosion, dilatacion, apertura, cierre):
        assert operacion(mascara, elemento_disco(1)).dtype == bool
    np.testing.assert_array_equal(mascara, copia)
