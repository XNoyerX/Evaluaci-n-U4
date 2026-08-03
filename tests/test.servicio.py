from servicio import Servicio


def test_crear_servicio():

    servicio = Servicio(
        1,
        "Juan",
        "Nissan",
        "Cambio de aceite",
        500
    )

    cliente = servicio.cliente


    assert cliente == "Juan"


def test_costo_mayor_a_cero():

    servicio = Servicio(
        2,
        "Pedro",
        "Ford",
        "Afinación",
        1000
    )

    costo = servicio.costo

    assert costo > 0