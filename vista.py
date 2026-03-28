"""Módulo que contiene la interfaz gráfica de la aplicación."""

import tkinter as tk
from tkinter import ttk
from controlador import Controlador, EntradaError


class GestorContrasenasApp:
    """Clase principal que maneja la ventana de Tkinter."""

    def __init__(self):
        """Inicializa ventana, controlador y variables de Tkinter."""
        self.ventana = tk.Tk()
        self.ventana.geometry("500x550")
        self.ventana.title("Gestor de contraseñas")

        self.controlador = Controlador()

        self.v0 = tk.StringVar()
        self.v1 = tk.StringVar()
        self.v2 = tk.StringVar()
        self.v3 = tk.StringVar()

        self._crear_interfaz()
        self.actualizar_treeview()

    def _crear_interfaz(self):
        """Crea y posiciona los widgets en la ventana."""
        frame_form = tk.Frame(self.ventana)
        frame_form.pack(pady=15)

        tk.Label(frame_form, text="Ingrese sus datos").grid(
            row=0, column=0, columnspan=4, sticky=tk.W
        )
        tk.Label(frame_form, text="Nombre del Sitio").grid(
            row=1, column=0, sticky=tk.W
        )
        tk.Label(frame_form, text="Usuario").grid(
            row=2, column=0, sticky=tk.W
        )
        tk.Label(frame_form, text="Contraseña").grid(
            row=3, column=0, sticky=tk.W
        )
        tk.Label(frame_form, text="URL").grid(
            row=4, column=0, sticky=tk.W
        )

        tk.Entry(
            frame_form, textvariable=self.v0, width=20
        ).grid(row=1, column=2)
        tk.Entry(
            frame_form, textvariable=self.v1, width=20
        ).grid(row=2, column=2)
        tk.Entry(
            frame_form, textvariable=self.v2, width=20
        ).grid(row=3, column=2)
        tk.Entry(
            frame_form, textvariable=self.v3, width=20
        ).grid(row=4, column=2)

        frame_button = tk.Frame(self.ventana)
        frame_button.pack(pady=10)

        tk.Button(
            frame_button, text="Alta", command=self.ejecutar_alta
        ).grid(row=0, column=0, padx=10)

        tk.Button(
            frame_button, text="Borrar", command=self.ejecutar_borrar
        ).grid(row=0, column=1, padx=10)

        tk.Button(
            frame_button, text="Consultar", command=self.ejecutar_consulta
        ).grid(row=0, column=2, padx=10)

        tk.Button(
            frame_button, text="Modificar",
            command=self.ejecutar_modificar
        ).grid(row=0, column=3, padx=10)

        frame_tree = tk.Frame(self.ventana)
        frame_tree.pack(pady=10, fill=tk.BOTH, expand=True, padx=50)

        self.tree = ttk.Treeview(frame_tree, show="headings")
        self.tree["columns"] = ("col0", "col1", "col2", "col3")
        self.tree.column("col0", width=100, anchor=tk.W)
        self.tree.column("col1", width=100)
        self.tree.column("col2", width=100)
        self.tree.column("col3", width=100)
        self.tree.heading("col0", text="Nombre")
        self.tree.heading("col1", text="Usuario")
        self.tree.heading("col2", text="Contraseña")
        self.tree.heading("col3", text="URL")
        self.tree.pack(fill=tk.BOTH, expand=True)

    def actualizar_treeview(self, datos_filtrados=None):
        """Limpia la tabla visual y repuebla con datos.

        :param datos_filtrados: Registros a mostrar (None=todos).
        :type datos_filtrados: list o None
        """
        records = self.tree.get_children()
        for element in records:
            self.tree.delete(element)

        if datos_filtrados is None:
            datos = self.controlador.obtener_todos_los_registros()
            for fila in datos:
                self.tree.insert(
                    '', 'end',
                    values=(
                        fila['nombre_sitio'],
                        fila['usuario'],
                        fila['contra'],
                        fila['url']
                    )
                )
        else:
            for fila in datos_filtrados:
                self.tree.insert(
                    '', 'end',
                    values=(
                        fila.nombre_sitio,
                        fila.usuario,
                        fila.contra,
                        fila.url
                    )
                )

    def ejecutar_modificar(self):
        """Intenta modificar un registro y maneja excepciones."""
        nombre = self.v0.get()
        usuario = self.v1.get()
        contra = self.v2.get()
        url = self.v3.get()

        try:
            self.controlador.modificar_registro(
                nombre, usuario, contra, url
            )
            self.actualizar_treeview()
            self._limpiar_campos()
            print("Éxito: Registro modificado correctamente.")

        except EntradaError as error_val:
            error_val.registrar_error()
            print(f"Error de validación: {error_val.mensaje}")

    def ejecutar_alta(self):
        """Intenta guardar un registro nuevo y maneja excepciones."""
        nombre = self.v0.get()
        usuario = self.v1.get()
        contra = self.v2.get()
        url = self.v3.get()

        try:
            self.controlador.alta_registro(nombre, usuario, contra, url)
            self.actualizar_treeview()
            self._limpiar_campos()
            print("Éxito: Registro guardado correctamente.")

        except EntradaError as error_val:
            error_val.registrar_error()
            print(f"Error de validación: {error_val.mensaje}")

    def ejecutar_consulta(self):
        """Filtra y actualiza la tabla con las coincidencias."""
        texto_buscado = self.v0.get()
        if not texto_buscado:
            self.actualizar_treeview()
            return

        resultados = self.controlador.consultar_registro(texto_buscado)
        self.actualizar_treeview(datos_filtrados=resultados)

    def ejecutar_borrar(self):
        """Elimina el registro seleccionado en el Treeview."""
        seleccion = self.tree.selection()
        if not seleccion:
            print("Aviso: Seleccione un registro para borrar.")
            return

        item_seleccionado = seleccion[0]
        valores_fila = self.tree.item(item_seleccionado, "values")
        nombre_a_borrar = valores_fila[0]

        self.controlador.borrar_registro(nombre_a_borrar)
        self.actualizar_treeview()
        print("Éxito: Registro eliminado.")

    def _limpiar_campos(self):
        """Limpia los campos de entrada de texto en la interfaz."""
        self.v0.set("")
        self.v1.set("")
        self.v2.set("")
        self.v3.set("")

    def iniciar(self):
        """Inicia el bucle principal de la aplicación."""
        self.ventana.mainloop()
