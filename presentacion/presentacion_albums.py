
from .presentacion_posts import ejecutar_menu
from negocio import negocio_albums

def menu_albums():
    ejecutar_menu("albums", negocio_albums)
