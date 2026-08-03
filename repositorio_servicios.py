from conexion import Conexion
from servicio import Servicio
from exceptions.errores import ServicioNoEncontradoError, CostoInvalidoError


class RepositorioServicios:

    def registrar(self, servicio):

        if servicio.costo <= 0:
            raise CostoInvalidoError("El costo debe ser mayor que cero.")

        conexion = None
        cursor = None

        try:
            conexion = Conexion.conectar()
            cursor = conexion.cursor()

            sql = """
            INSERT INTO servicios(cliente, vehiculo, tipo_servicio, costo)
            VALUES (%s,%s,%s,%s)
            """

            valores = (
                servicio.cliente,
                servicio.vehiculo,
                servicio.tipo_servicio,
                servicio.costo
            )

            cursor.execute(sql, valores)
            conexion.commit()

        except Exception as e:
            print("Error:", e)

        else:
            print("Servicio registrado correctamente.")

        finally:
            if cursor:
                cursor.close()

            if conexion:
                conexion.close()

    def mostrar(self):

        conexion = None
        cursor = None

        try:

            conexion = Conexion.conectar()
            cursor = conexion.cursor()

            cursor.execute("SELECT * FROM servicios")

            registros = cursor.fetchall()

            lista = []

            for fila in registros:

                servicio = Servicio(
                    fila[0],
                    fila[1],
                    fila[2],
                    fila[3],
                    fila[4]
                )

                lista.append(servicio)

            return lista

        except Exception as e:
            print("Error:", e)
            return []

        finally:

            if cursor:
                cursor.close()

            if conexion:
                conexion.close()

    def buscar(self, id):

        conexion = None
        cursor = None

        try:

            conexion = Conexion.conectar()
            cursor = conexion.cursor()

            sql = "SELECT * FROM servicios WHERE id=%s"

            cursor.execute(sql, (id,))

            fila = cursor.fetchone()

            if fila is None:
                raise ServicioNoEncontradoError(
                    "Servicio no encontrado."
                )

            return Servicio(
                fila[0],
                fila[1],
                fila[2],
                fila[3],
                fila[4]
            )

        finally:

            if cursor:
                cursor.close()

            if conexion:
                conexion.close()

    def actualizar(self, servicio):

        if servicio.costo <= 0:
            raise CostoInvalidoError(
                "El costo debe ser mayor a cero."
            )

        conexion = None
        cursor = None

        try:

            conexion = Conexion.conectar()
            cursor = conexion.cursor()

            sql = """
            UPDATE servicios
            SET cliente=%s,
                vehiculo=%s,
                tipo_servicio=%s,
                costo=%s
            WHERE id=%s
            """

            valores = (
                servicio.cliente,
                servicio.vehiculo,
                servicio.tipo_servicio,
                servicio.costo,
                servicio.id
            )

            cursor.execute(sql, valores)
            conexion.commit()

            if cursor.rowcount == 0:
                raise ServicioNoEncontradoError(
                    "No existe ese servicio."
                )

        finally:

            if cursor:
                cursor.close()

            if conexion:
                conexion.close()

    def eliminar(self, id):

        conexion = None
        cursor = None

        try:

            conexion = Conexion.conectar()
            cursor = conexion.cursor()

            sql = "DELETE FROM servicios WHERE id=%s"

            cursor.execute(sql, (id,))
            conexion.commit()

            if cursor.rowcount == 0:
                raise ServicioNoEncontradoError(
                    "No existe ese servicio."
                )

        finally:

            if cursor:
                cursor.close()

            if conexion:
                conexion.close()