"""Datos de prueba que comparten los tests de las dos apps.

La base de datos de prueba empieza vacía en cada test. Estos fixtures crean
los materiales y pedidos que cada test pide por su nombre.
"""

import pytest

from inventario.models import Material
from pedidos.models import Pedido


@pytest.fixture
def pla_blanco(db):
    return Material.objects.create(nombre="PLA", color="Blanco", cantidad=1000)


@pytest.fixture
def petg_gris(db):
    return Material.objects.create(nombre="PETG", color="Gris", cantidad=700)


@pytest.fixture
def marta(db, petg_gris):
    return Pedido.objects.create(
        cliente="Marta", pieza="0005.stl", material=petg_gris, cantidad=6
    )


@pytest.fixture
def irisas(db, petg_gris):
    return Pedido.objects.create(
        cliente="Irisas", pieza="0008.stl", material=petg_gris, cantidad=1
    )
