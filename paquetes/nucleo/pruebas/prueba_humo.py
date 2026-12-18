"""Prueba de humo: los paquetes de Lacrum están instalados."""

import importlib
import sys

import pytest

PAQUETES = ("lacrum_nucleo",)


def prueba_python_es_3_13() -> None:
    assert sys.version_info[:2] == (3, 13)


@pytest.mark.parametrize("paquete", PAQUETES)
def prueba_paquete_importable(paquete: str) -> None:
    assert importlib.import_module(paquete).__name__ == paquete
