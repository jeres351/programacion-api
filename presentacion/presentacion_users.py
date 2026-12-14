from negocio import negocio_users
from presentacion.utilidades import ejecutar_menu


def menu_users():
    ejecutar_menu("users", negocio_users)