from servicio import Servicio


def test_actualizar_datos():

    servicio = Servicio(
        1,
        "Juan",
        "Nissan",
        "Cambio de aceite",
        500
    )

    servicio.cliente = "Carlos"
    servicio.costo = 850

    assert servicio.cliente == "Carlos"
    assert servicio.costo == 850