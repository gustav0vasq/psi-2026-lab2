"""Comando psi-lab2: regenera las figuras y tablas del informe."""

import argparse
from pathlib import Path

from psi_lab.lab2.datos import DIR_DATOS, cargar
from psi_lab.lab2.figuras import generar


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="psi-lab2", description="Regenera las figuras y tablas del informe."
    )
    parser.add_argument("-d", "--datos", default=DIR_DATOS, help="carpeta con los seis FITS")
    parser.add_argument("-o", "--salida", default="out", help="carpeta de salida")
    parser.add_argument(
        "--sintetico", action="store_true", help="omite las figuras que leen los FITS (CI)"
    )
    args = parser.parse_args(argv)

    salida = Path(args.salida)
    salida.mkdir(parents=True, exist_ok=True)

    datos = None if args.sintetico else cargar(args.datos)
    nombres = generar(salida, datos)

    print(f"{len(nombres)} figuras generadas en {salida}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
