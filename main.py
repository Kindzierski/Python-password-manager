"""Módulo principal para la ejecución de la aplicación.

Este script es el punto de entrada del Gestor de Contraseñas.
Se encarga de importar la vista, instanciar la aplicación
y arrancar el bucle principal de la interfaz gráfica.
"""

from vista import GestorContrasenasApp


if __name__ == "__main__":
    app = GestorContrasenasApp()
    app.iniciar()
