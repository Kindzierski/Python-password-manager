"""Módulo que gestiona la base de datos y el modelo MVC de la app."""

import peewee

db = peewee.SqliteDatabase("contras.db")


class BaseModel(peewee.Model):
    """Clase base para los modelos de Peewee.

    Establece la conexión con la base de datos SQLite principal.
    """

    class Meta:
        """Metadatos de la clase base."""

        database = db


class GestorContras(BaseModel):
    """Modelo que representa la tabla en la base de datos.

    Define las columnas y los tipos de datos en SQLite.
    """

    nombre_sitio = peewee.CharField(max_length=100)
    usuario = peewee.CharField(null=True)
    contra = peewee.CharField()
    url = peewee.CharField(null=True)

    class Meta:
        """Metadatos del modelo."""

        table_name = "passwords"


class ModeloGestor:
    """Clase administradora para operaciones ABMC en la BD."""

    def __init__(self):
        """Conecta a la base de datos y crea tablas si no existen."""
        db.connect()
        db.create_tables([GestorContras], safe=True)
        db.close()

    def save_password(self, site, user, encrypted_pw, url_link=None):
        """Guarda un nuevo registro de contraseña de forma segura.

        :param site: Nombre del sitio web.
        :type site: str
        :param user: Nombre de usuario registrado en el sitio.
        :type user: str
        :param encrypted_pw: Contraseña del usuario.
        :type encrypted_pw: str
        :param url_link: Dirección web del sitio (opcional).
        :type url_link: str o None
        :return: Instancia del nuevo registro creado.
        :rtype: GestorContras
        """
        with db.atomic():
            return GestorContras.create(
                nombre_sitio=site,
                usuario=user,
                contra=encrypted_pw,
                url=url_link
            )

    def get_passwords_by_site(self, name):
        """Busca contraseñas que coincidan parcialmente con el nombre.

        :param name: Texto o nombre del sitio a buscar.
        :type name: str
        :return: Una consulta iterable con los registros encontrados.
        :rtype: peewee.ModelSelect
        """
        return GestorContras.select().where(
            GestorContras.nombre_sitio.contains(name)
        )

    def modificar_password(self, site, user, new_pw, new_url):
        """Actualiza los datos de un registro buscando por sitio.

        :param site: Nombre del sitio existente a modificar.
        :type site: str
        :param user: Nuevo nombre de usuario.
        :type user: str
        :param new_pw: Nueva contraseña.
        :type new_pw: str
        :param new_url: Nueva dirección web.
        :type new_url: str
        :return: Cantidad de filas modificadas.
        :rtype: int
        """
        query = GestorContras.update(
            usuario=user,
            contra=new_pw,
            url=new_url
        ).where(GestorContras.nombre_sitio == site)
        return query.execute()

    def get_all_passwords(self):
        """Retorna todos los registros en formato de diccionario.

        :return: Lista de todos los registros guardados.
        :rtype: list[dict]
        """
        return list(GestorContras.select().dicts())

    def borrar_password(self, nombre_sitio):
        """Elimina un registro específico de la base de datos.

        :param nombre_sitio: Nombre exacto del sitio a eliminar.
        :type nombre_sitio: str
        :return: Cantidad de filas eliminadas.
        :rtype: int
        """
        query = GestorContras.delete().where(
            GestorContras.nombre_sitio == nombre_sitio
        )
        return query.execute()
