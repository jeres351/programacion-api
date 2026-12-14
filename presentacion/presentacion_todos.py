from negocio import negocio_todos
from presentacion.utilidades import ejecutar_menu


def menu_todos():
    ejecutar_menu("todos", negocio_todos)