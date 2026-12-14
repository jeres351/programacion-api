
from .presentacion_posts import ejecutar_menu
from negocio import negocio_todos

def menu_todos():
    ejecutar_menu("todos", negocio_todos)
