
from .presentacion_posts import ejecutar_menu
from negocio import negocio_comments

def menu_comments():
    ejecutar_menu("comments", negocio_comments)
