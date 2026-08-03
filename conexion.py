import mysql.connector

class Conexion:

    @staticmethod
    def conectar():
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password="Noyer131Jn",
            database="taller_mecanico"
        )
        