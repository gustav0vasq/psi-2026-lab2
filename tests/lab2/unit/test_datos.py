import numpy as np
import pytest
from astropy.io import fits

from psi_lab.lab2.datos import NOMBRES, cargar


def test_cargar_lee_los_seis_fits_como_float32(tmp_path):
    for i, nombre in enumerate(NOMBRES):
        fits.writeto(tmp_path / f"{nombre}.fits", np.full((4, 5), i, dtype=np.float32))
    datos = cargar(tmp_path)
    assert set(datos) == set(NOMBRES)
    for i, nombre in enumerate(NOMBRES):
        assert datos[nombre].dtype == np.float32
        assert datos[nombre].shape == (4, 5)
        assert np.all(datos[nombre] == i)


def test_cargar_informa_los_archivos_faltantes(tmp_path):
    with pytest.raises(FileNotFoundError, match="haz_primario.fits"):
        cargar(tmp_path)
