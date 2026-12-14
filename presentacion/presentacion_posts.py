from prettytable import PrettyTable
from negocio import negocio_posts

CAMPOS = {
    "posts": ["userId", "title", "body"],
    "comments": ["postId", "name", "email", "body"],
    "albums": ["userId", "title"],
    "photos": ["albumId", "title", "url", "thumbnailUrl"],
    "todos": ["userId", "title", "completed"],
    "users": ["name", "username", "email", "address",
              "phone", "website", "company"],
}


def solicitar_datos(recurso):
    datos = {}

    for campo in CAMPOS[recurso]:
        if campo == "completed":
            while True:
                valor = input(f"{campo} (s/n): ").strip().lower()
                if valor in ("s", "n"):
                    datos[campo] = valor == "s"
                    break
                print("Ingresa s o n.")

        elif campo in ("userId", "postId", "albumId"):
            while True:
                try:
                    valor = int(input(f"{campo}: "))
                    if valor > 0:
                        datos[campo] = valor
                        break
                    print("El valor debe ser mayor que cero.")
                except ValueError:
                    print("Debes ingresar un número entero.")

        elif campo in ("address", "company"):
            datos[campo] = solicitar_objeto(campo)

        else:
            while True:
                valor = input(f"{campo}: ").strip()
                if valor:
                    datos[campo] = valor
                    break
                print("El campo no puede estar vacío.")

    return datos


def solicitar_texto(etiqueta):
    while True:
        valor = input(f"{etiqueta}: ").strip()
        if valor:
            return valor
        print("El campo no puede estar vacío.")


def solicitar_objeto(tipo):
    if tipo == "address":
        return {
            "street": solicitar_texto("Calle"),
            "suite": solicitar_texto("Departamento"),
            "city": solicitar_texto("Ciudad"),
            "zipcode": solicitar_texto("Código postal"),
            "geo": {
                "lat": solicitar_texto("Latitud"),
                "lng": solicitar_texto("Longitud")
            }
        }

    if tipo == "company":
        return {
            "name": solicitar_texto("Nombre empresa"),
            "catchPhrase": solicitar_texto("Frase comercial"),
            "bs": solicitar_texto("Actividad")
        }

    raise ValueError(f"Tipo de objeto no reconocido: {tipo}")



def mostrar_resultado(resultado):
    if isinstance(resultado, list):
        if not resultado:
            print("No hay registros.")
            return

        tabla = PrettyTable()
        tabla.field_names = list(resultado[0].keys())

        for registro in resultado:
            tabla.add_row([
                str(registro.get(campo, ""))
                for campo in tabla.field_names
            ])

        print(tabla)

    elif isinstance(resultado, dict):
        for campo, valor in resultado.items():
            print(f"{campo}: {valor}")
    else:
        print(resultado)


def menu_posts():
    ejecutar_menu("posts", negocio_posts)


def solicitar_id(recurso, operacion):
    while True:
        try:
            identificador = int(input("Ingresa el ID: "))

            if identificador < 1:
                print("El ID debe ser mayor que cero.")
                continue

            if recurso == "posts" and operacion in ("GET", "PUT") and identificador > 100:
                print("Para posts, el ID debe estar entre 1 y 100.")
                continue

            return identificador

        except ValueError:
            print("Ingresa un número entero válido.")


def ejecutar_menu(recurso, modulo):
    while True:
        print(f"\n===== {recurso.upper()} =====")
        print("1. GET - Consultar todos")
        print("2. GET - Consultar por ID")
        print("3. POST - Crear")
        print("4. PUT - Actualizar")
        print("5. DELETE - Eliminar")
        print("6. Volver")

        opcion = input("Selecciona una opción: ").strip()

        if opcion == "6":
            break

        if opcion == "1":
            exito, resultado = modulo.obtener_todos()

        elif opcion == "2":
            identificador = solicitar_id(recurso, "GET")
            exito, resultado = modulo.obtener_por_id(identificador)

        elif opcion == "3":
            datos = solicitar_datos(recurso)
            exito, resultado = modulo.crear(datos)

        elif opcion == "4":
            identificador = solicitar_id(recurso, "PUT")
            datos = solicitar_datos(recurso)
            exito, resultado = modulo.actualizar(identificador, datos)

        elif opcion == "5":
            identificador = solicitar_id(recurso, "DELETE")
            exito, resultado = modulo.eliminar(identificador)

        else:
            print("Opción inválida.")
            continue

        if exito:
            print("\nOperación exitosa:")
        else:
            print("\nError en la solicitud:")

        mostrar_resultado(resultado)
        input("\nPresiona Enter para continuar...")
