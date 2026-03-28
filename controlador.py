"""Módulo controlador que maneja la lógica y las validaciones."""

import os
import re
import datetime
from modelo import ModeloGestor


class EntradaError(Exception):
    """Excepción por errores de validación en entradas del usuario.

    :param mensaje: Explicación detallada del error de validación.
    :type mensaje: str
    """

    def __init__(self, mensaje):
        """Inicializa la excepción de entrada."""
        self.mensaje = mensaje
        self.fecha = datetime.datetime.now()
        self.archivo = "controlador.py"

    def registrar_error(self):
        """Registra los detalles del error en un archivo log.txt."""
        ruta = os.path.dirname(os.path.abspath(__file__)) + "\\log.txt"
        with open(ruta, 'a', encoding='utf-8') as log:
            print(
                'Se ha dado un error de validacion:',
                self.archivo,
                self.fecha,
                self.mensaje,
                file=log
            )


class Controlador:
    """Clase principal que comunica la Vista con el Modelo."""

    def __init__(self):
        """Inicializa el controlador instanciando el modelo."""
        self.modelo = ModeloGestor()

    def _validar_datos(self, nombre, contra):
        """Verifica que los datos cumplan requisitos de seguridad.

        :param nombre: Nombre del sitio a validar.
        :type nombre: str
        :param contra: Contraseña a validar.
        :type contra: str
        :raises EntradaError: Si hay campos vacíos o símbolos raros.
        """
        if not nombre or not contra:
            raise EntradaError("Campos obligatorios vacíos.")

        if not re.match(r"^[a-zA-Z0-9\s]+$", nombre):
            raise EntradaError("El nombre contiene símbolos inválidos.")

    def alta_registro(self, nombre, usuario, contra, url):
        """Valida y delega la creación de un nuevo registro.

        :param nombre: Nombre del sitio web.
        :type nombre: str
        :param usuario: Nombre de usuario.
        :type usuario: str
        :param contra: Contraseña del registro.
        :type contra: str
        :param url: URL del sitio web.
        :type url: str
        """
        self._validar_datos(nombre, contra)
        self.modelo.save_password(nombre, usuario, contra, url)

    def borrar_registro(self, nombre_sitio):
        """Delega la eliminación de un registro al modelo.

        :param nombre_sitio: Nombre del sitio a borrar.
        :type nombre_sitio: str
        """
        self.modelo.borrar_password(nombre_sitio)

    def modificar_registro(self, nombre, usuario, contra, url):
        """Valida y delega la modificación de un registro.

        :param nombre: Nombre del sitio web.
        :type nombre: str
        :param usuario: Nuevo nombre de usuario.
        :type usuario: str
        :param contra: Nueva contraseña.
        :type contra: str
        :param url: Nueva URL.
        :type url: str
        """
        self._validar_datos(nombre, contra)
        self.modelo.modificar_password(nombre, usuario, contra, url)

    def consultar_registro(self, texto_buscado):
        """Filtra y devuelve registros que coincidan con la búsqueda.

        :param texto_buscado: Fragmento de texto a buscar.
        :type texto_buscado: str
        :return: Lista de objetos encontrados.
        :rtype: list
        """
        return list(self.modelo.get_passwords_by_site(texto_buscado))

    def obtener_todos_los_registros(self):
        """Devuelve todos los registros de la base de datos.

        :return: Lista de todos los registros.
        :rtype: list[dict]
        """
        return self.modelo.get_all_passwords()
