import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

from servicio import Servicio
from controlador_servicios import ControladorServicios
from repositorio_servicios import RepositorioServicios


class InterfazTkinter:

    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Taller Mecánico")
        self.root.geometry("900x600")
        self.root.resizable(False, False)

        self.repositorio = RepositorioServicios()
        self.controlador = ControladorServicios(self.repositorio)

        self.crear_componentes()
        self.cargar_tabla()

    def crear_componentes(self):
        tk.Label(self.root, text="Cliente").place(x=20, y=20)
        self.txtCliente = tk.Entry(self.root, width=35)
        self.txtCliente.place(x=120, y=20)

        tk.Label(self.root, text="Vehículo").place(x=20, y=60)
        self.txtVehiculo = tk.Entry(self.root, width=35)
        self.txtVehiculo.place(x=120, y=60)

        tk.Label(self.root, text="Tipo Servicio").place(x=20, y=100)
        self.txtTipo = tk.Entry(self.root, width=35)
        self.txtTipo.place(x=120, y=100)

        tk.Label(self.root, text="Costo").place(x=20, y=140)
        self.txtCosto = tk.Entry(self.root, width=35)
        self.txtCosto.place(x=120, y=140)

        tk.Label(self.root, text="ID").place(x=655, y=145)
        self.txtID = tk.Entry(self.root, width=35)
        self.txtID.place(x=675, y=145)

        tk.Button(self.root, text="Registrar", width=15, command=self.registrar).place(x=500, y=20)
        tk.Button(self.root, text="Actualizar", width=15, command=self.actualizar).place(x=500, y=60)
        tk.Button(self.root, text="Eliminar", width=15, command=self.eliminar).place(x=500, y=100)
        tk.Button(self.root, text="Buscar", width=15, command=self.buscar).place(x=725, y=115)


        self.tabla = ttk.Treeview(
            self.root,
            columns=("1", "2", "3", "4", "5"),
            show="headings",
            height=12
        )

        self.tabla.heading("1", text="ID")
        self.tabla.heading("2", text="Cliente")
        self.tabla.heading("3", text="Vehículo")
        self.tabla.heading("4", text="Servicio")
        self.tabla.heading("5", text="Costo")

        self.tabla.column("1", width=60)
        self.tabla.column("2", width=180)
        self.tabla.column("3", width=180)
        self.tabla.column("4", width=180)
        self.tabla.column("5", width=120)

        self.tabla.place(x=20, y=250)
        self.tabla.bind("<<TreeviewSelect>>", self.seleccionar)

    def cargar_tabla(self):
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)

        lista = self.controlador.mostrar()
        for servicio in lista:
            self.tabla.insert(
                "",
                tk.END,
                values=(
                    servicio.id,
                    servicio.cliente,
                    servicio.vehiculo,
                    servicio.tipo_servicio,
                    servicio.costo
                )
            )

    def limpiar(self):
        self.txtID.delete(0, tk.END)
        self.txtCliente.delete(0, tk.END)
        self.txtVehiculo.delete(0, tk.END)
        self.txtTipo.delete(0, tk.END)
        self.txtCosto.delete(0, tk.END)

    def registrar(self):
        try:
            servicio = Servicio(
                None,
                self.txtCliente.get(),
                self.txtVehiculo.get(),
                self.txtTipo.get(),
                float(self.txtCosto.get())
            )
            self.controlador.registrar(servicio)
            messagebox.showinfo("Éxito", "Servicio registrado correctamente.")
            self.limpiar()
            self.cargar_tabla()
        except Exception as e:
            raise e

    def buscar(self):
        try:
            servicio = self.controlador.buscar(int(self.txtID.get()))

            self.txtID.delete(0, tk.END)
            self.txtID.insert(0, servicio.id)

            self.txtCliente.delete(0, tk.END)
            self.txtCliente.insert(0, servicio.cliente)

            self.txtVehiculo.delete(0, tk.END)
            self.txtVehiculo.insert(0, servicio.vehiculo)

            self.txtTipo.delete(0, tk.END)
            self.txtTipo.insert(0, servicio.tipo_servicio)

            self.txtCosto.delete(0, tk.END)
            self.txtCosto.insert(0, servicio.costo)

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def actualizar(self):
        try:

            if self.txtID.get() == "":
                messagebox.showwarning(
                "Aviso",
                "Selecciona o escribe un ID primero."
                )
                return

            servicio = Servicio(
                int(self.txtID.get()),
                self.txtCliente.get(),
                self.txtVehiculo.get(),
                self.txtTipo.get(),
                float(self.txtCosto.get())
            )

            self.controlador.actualizar(servicio)

            messagebox.showinfo(
                "Éxito",
                "Servicio actualizado."
            )

            self.cargar_tabla()
            self.limpiar()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def eliminar(self):
        try:
            self.controlador.eliminar(int(self.txtID.get()))
            messagebox.showinfo("Éxito", "Servicio eliminado.")
            self.cargar_tabla()
            self.limpiar()
        except Exception as e:
            messagebox.showerror("Error", str(e))
    def seleccionar(self, event):

        fila = self.tabla.selection()

        if fila:
            datos = self.tabla.item(fila[0])["values"]

            self.txtID.delete(0, tk.END)
            self.txtID.insert(0, datos[0])

            self.txtCliente.delete(0, tk.END)
            self.txtCliente.insert(0, datos[1])

            self.txtVehiculo.delete(0, tk.END)
            self.txtVehiculo.insert(0, datos[2])

            self.txtTipo.delete(0, tk.END)
            self.txtTipo.insert(0, datos[3])

            self.txtCosto.delete(0, tk.END)
            self.txtCosto.insert(0, datos[4])


if __name__ == "__main__":
    root = tk.Tk()
    app = InterfazTkinter(root)
    root.mainloop()