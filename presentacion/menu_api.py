
from auxiliares.menus import OPCIONES_MENU
from .presentacion_posts import menu_posts
from .presentacion_comments import menu_comments
from .presentacion_albums import menu_albums
from .presentacion_photos import menu_photos
from .presentacion_todos import menu_todos
from .presentacion_users import menu_users

def menu_principal():
    menus = {
        "posts": menu_posts,
        "comments": menu_comments,
        "albums": menu_albums,
        "photos": menu_photos,
        "todos": menu_todos,
        "users": menu_users,
    }

    while True:
        print("\n===== API JSONPLACEHOLDER =====")
        for opcion, recurso in OPCIONES_MENU.items():
            print(f"{opcion}. {recurso.capitalize()}")

        opcion = input("Selecciona un recurso: ").strip()
        recurso = OPCIONES_MENU.get(opcion)

        if recurso == "salir":
            print("Hasta pronto.")
            break
        elif recurso in menus:
            menus[recurso]()
        else:
            print("Opción inválida.")
