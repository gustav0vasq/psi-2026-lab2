# PSI 2-2026 - Laboratorio 2: del píxel al catálogo

![CI](https://github.com/gustav0vasq/psi-2026-lab2/actions/workflows/ci.yml/badge.svg)

## Datos
No se versionan. Descomprimir el zip de Classroom en `data/`, o apuntar `PSI_DATOS` a otra carpeta.
Archivos esperados: `campo_a.fits`, `campo_a_ep2.fits`, `campo_b.fits`, `campo_b_ep2.fits`,
`haz.fits` y `haz_primario.fits`. El CI usa solo imágenes sintéticas.

## Instalación y uso sin Docker
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest -v
ruff check .
psi-lab2                  # figuras y tablas en out/ (opciones: --datos, --salida, --sintetico)
```

## Uso con Docker
```bash
docker compose build
docker compose run --rm tests
docker compose run --rm lab2
PSI_DATOS=/ruta/a/los/fits docker compose run --rm lab2
```
Si el usuario del host no tiene UID/GID 1000: `export HOST_UID=$(id -u) HOST_GID=$(id -g)`.

## Reglas de implementación
- Cálculo solo con NumPy, también en las pruebas. Sin SciPy, scikit-image, OpenCV, photutils, sep ni Pyralysis.
- De Astropy solo `astropy.io.fits`. Las coordenadas son píxeles (eje 0 = y, eje 1 = x).
- No fijar en el código números medidos en los FITS públicos: hay un par oculto con otros parámetros.

## Interfaz pública (módulo, firma, unidades, forma)
Las firmas obligatorias no se cambian. Completar unidades y formas al implementar.

| Módulo | Función | Argumentos | Retorna |
|---|---|---|---|
| `psi_lab.lab2.contraste` | `estiramiento(img, modo, gamma=1.0)` | | |
| `psi_lab.lab2.filtrado` | `convolucion(img, kernel)` | | |
| `psi_lab.lab2.filtrado` | `kernel_gaussiano(sigma, n)` | | |
| `psi_lab.lab2.filtrado` | `kernel_promedio(n)` | | |
| `psi_lab.lab2.filtrado` | `mediana(img, n)` | | |
| `psi_lab.lab2.umbral` | `sigma_mad(img, mascara=None)` | | |
| `psi_lab.lab2.umbral` | `umbral_otsu(img)` | | |
| `psi_lab.lab2.umbral` | `binarizar(img, umbral)` | | |
| `psi_lab.lab2.geometria` | `desplazar(img, dy, dx, metodo)` | | |
| `psi_lab.lab2.geometria` | `estimar_desplazamiento(referencia, imagen)` | | |
| `psi_lab.lab2.morfologia` | `sobel(img)` | | |
| `psi_lab.lab2.morfologia` | `elemento_disco(radio)` | | |
| `psi_lab.lab2.morfologia` | `erosion(mascara, ee)` | | |
| `psi_lab.lab2.morfologia` | `dilatacion(mascara, ee)` | | |
| `psi_lab.lab2.morfologia` | `apertura(mascara, ee)` | | |
| `psi_lab.lab2.morfologia` | `cierre(mascara, ee)` | | |
| `psi_lab.lab2.hough` | `hough(mascara, n_angulos=180)` | | |
| `psi_lab.lab2.catalogo` | `inyectar(imagen, haz, haz_primario, y, x, flujo)` | | |
| `psi_lab.lab2.catalogo` | `catalogo(imagen, haz, haz_primario)` | | |
| `psi_lab.lab2.datos` | `cargar(directorio)` | directorio con los seis FITS | diccionario de arreglos `float32` 2D |

## Estructura
`src/psi_lab/lab2/` (código; `figuras/` con un archivo `fig_*.py` por figura),
`tests/lab2/{unit,integration}/`, `informe/` (LaTeX y `lab2.pdf`), `data/` y `out/` (no versionados).

Cada prueba marcada `skip(reason="pendiente")` es una propiedad exigida por el enunciado:
quitar la marca al implementarla.
