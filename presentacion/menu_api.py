from auxiliares.menus import OPCIONES_MENU
from presentacion.presentacion_albums import menu_albums
from presentacion.presentacion_comments import menu_comments
from presentacion.presentacion_photos import menu_photos
from presentacion.presentacion_posts import menu_posts
from presentacion.presentacion_todos import menu_todos
from presentacion.presentacion_users import menu_users

MENUS = {
    "posts": menu_posts,
    "comments": menu_comments,
    "albums": menu_albums,
    "photos": menu_photos,
    "todos": menu_todos,
    "users": menu_users,
}


def menu_principal():
    while True:
        print("\n===== API JSONPLACEHOLDER =====")
        for opcion, recurso in OPCIONES_MENU.items():
            print(f"{opcion}. {recurso.capitalize()}")

        opcion = input("Selecciona un recurso: ").strip()
        recurso = OPCIONES_MENU.get(opcion)

        if recurso == "salir":
            print("Hasta pronto.")
            break
        elif recurso in MENUS:
            MENUS[recurso]()
        else:
            print("Opción inválida.")