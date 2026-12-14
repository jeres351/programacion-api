
from .presentacion_posts import ejecutar_menu
from negocio import negocio_photos

def menu_photos():
    ejecutar_menu("photos", negocio_photos)
