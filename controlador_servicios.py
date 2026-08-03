from servicio import Servicio


class ControladorServicios:

    def __init__(self, repositorio):
        self.repositorio = repositorio


    def registrar(self, servicio):
        return self.repositorio.registrar(servicio)


    def mostrar(self):
        return self.repositorio.mostrar()


    def buscar(self, id):
        return self.repositorio.buscar(id)


    def actualizar(self, servicio):
        return self.repositorio.actualizar(servicio)


    def eliminar(self, id):
        return self.repositorio.eliminar(id)