
from .presentacion_posts import ejecutar_menu
from negocio import negocio_users

def menu_users():
    ejecutar_menu("users", negocio_users)
