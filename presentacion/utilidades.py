import json

from prettytable import PrettyTable

from auxiliares.menus import OPCIONES_SUBMENU

CAMPOS = {
    "posts": ["userId", "title", "body"],
    "comments": ["postId", "name", "email", "body"],
    "albums": ["userId", "title"],
    "photos": ["albumId", "title", "url", "thumbnailUrl"],
    "todos": ["userId", "title", "completed"],
    "users": ["name", "username", "email", "address",
              "phone", "website", "company"],
}

# Cantidad de registros que tiene cada recurso en JSONPlaceholder
ID_MAXIMO = {
    "posts": 100,
    "comments": 500,
    "albums": 100,
    "photos": 5000,
    "todos": 200,
    "users": 10,
}

MAX_FILAS = 20


def solicitar_texto(etiqueta):
    while True:
        valor = input(f"{etiqueta}: ").strip()
        if valor:
            return valor
        print("El campo no puede estar vacío.")


def solicitar_entero(etiqueta, minimo=1, maximo=None):
    while True:
        try:
            valor = int(input(f"{etiqueta}: "))
        except ValueError:
            print("Debes ingresar un número entero.")
            continue

        if valor < minimo:
            print(f"El valor debe ser mayor o igual a {minimo}.")
        elif maximo is not None and valor > maximo:
            print(f"El valor debe estar entre {minimo} y {maximo}.")
        else:
            return valor


def solicitar_booleano(etiqueta):
    while True:
        valor = input(f"{etiqueta} (s/n): ").strip().lower()
        if valor in ("s", "n"):
            return valor == "s"
        print("Ingresa s o n.")


def solicitar_objeto(tipo):
    if tipo == "address":
        return {
            "street": solicitar_texto("Calle"),
            "suite": solicitar_texto("Departamento"),
            "city": solicitar_texto("Ciudad"),
            "zipcode": solicitar_texto("Código postal"),
            "geo": {
                "lat": solicitar_texto("Latitud"),
                "lng": solicitar_texto("Longitud"),
            },
        }

    if tipo == "company":
        return {
            "name": solicitar_texto("Nombre empresa"),
            "catchPhrase": solicitar_texto("Frase comercial"),
            "bs": solicitar_texto("Actividad"),
        }

    raise ValueError(f"Tipo de objeto no reconocido: {tipo}")


def solicitar_datos(recurso):
    datos = {}

    for campo in CAMPOS[recurso]:
        if campo == "completed":
            datos[campo] = solicitar_booleano(campo)
        elif campo in ("userId", "postId", "albumId"):
            datos[campo] = solicitar_entero(campo)
        elif campo in ("address", "company"):
            datos[campo] = solicitar_objeto(campo)
        else:
            datos[campo] = solicitar_texto(campo)

    return datos


def solicitar_id(recurso, operacion):
    # Para consultar o actualizar, el ID debe existir en la API.
    # DELETE acepta cualquier ID positivo.
    maximo = ID_MAXIMO[recurso] if operacion in ("GET", "PUT") else None
    return solicitar_entero("Ingresa el ID", 1, maximo)


def _resumir(valor):
    """Valor corto para mostrar dentro de una tabla."""
    if isinstance(valor, dict):
        for clave in ("city", "name"):
            if clave in valor:
                return valor[clave]
        return json.dumps(valor, ensure_ascii=False)
    return str(valor)


def _imprimir_dict(datos, nivel=0):
    sangria = "    " * nivel
    for campo, valor in datos.items():
        if isinstance(valor, dict):
            print(f"{sangria}{campo}:")
            _imprimir_dict(valor, nivel + 1)
        else:
            print(f"{sangria}{campo}: {valor}")


def mostrar_resultado(resultado):
    if isinstance(resultado, list):
        if not resultado:
            print("No hay registros.")
            return

        tabla = PrettyTable()
        tabla.field_names = list(resultado[0].keys())

        for registro in resultado[:MAX_FILAS]:
            tabla.add_row([_resumir(registro.get(c, ""))
                           for c in tabla.field_names])

        print(tabla)
        if len(resultado) > MAX_FILAS:
            print(f"Mostrando {MAX_FILAS} de {len(resultado)} registros.")

    elif isinstance(resultado, dict):
        _imprimir_dict(resultado)
    else:
        print(resultado)


def ejecutar_menu(recurso, modulo):
    while True:
        print(f"\n===== {recurso.upper()} =====")
        for opcion, texto in OPCIONES_SUBMENU.items():
            print(f"{opcion}. {texto}")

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

        print("\nOperación exitosa:" if exito else "\nError en la solicitud:")
        mostrar_resultado(resultado)
        input("\nPresiona Enter para continuar...")