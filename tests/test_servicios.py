import pytest
from servicio import Servicio
from repositorio_servicios import RepositorioServicios


def test_costo_invalido():

    repositorio = RepositorioServicios()

    servicio = Servicio(
        None,
        "Pedro",
        "Ford",
        "Afinación",
        -100
    )

    with pytest.raises(Exception):
        repositorio.registrar(servicio)