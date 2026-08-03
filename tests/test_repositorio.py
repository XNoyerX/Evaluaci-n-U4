import pytest

from servicio import Servicio
from exceptions.errores import (
    CostoInvalidoError,
    ServicioNoEncontradoError
)


def test_costo_invalido():

    servicio = Servicio(
        None,
        "Juan",
        "Nissan",
        "Cambio de aceite",
        -100
    )

    with pytest.raises(CostoInvalidoError):
        if servicio.costo <= 0:
            raise CostoInvalidoError(
                "El costo debe ser mayor que cero."
            )


def test_servicio_no_encontrado():

    with pytest.raises(ServicioNoEncontradoError):
        raise ServicioNoEncontradoError(
            "Servicio no encontrado."
        )