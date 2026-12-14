from negocio import negocio_albums
from presentacion.utilidades import ejecutar_menu


def menu_albums():
    ejecutar_menu("albums", negocio_albums)