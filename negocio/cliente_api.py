import requests

from auxiliares.urls import URLS


def solicitar(metodo, url, datos=None):
    try:
        respuesta = requests.request(metodo, url, json=datos, timeout=10)

        if 200 <= respuesta.status_code < 300:
            if not respuesta.content:
                return True, {"mensaje": "Operación realizada correctamente."}

            try:
                return True, respuesta.json()
            except ValueError:
                return True, {"respuesta": respuesta.text}

        return False, {
            "error": f"HTTP {respuesta.status_code}",
            "detalle": respuesta.text[:500],
        }

    except requests.RequestException as error:
        return False, {"error": str(error)}


def crear_recurso(nombre):
    """Devuelve las 5 operaciones CRUD de un recurso de la API."""
    url = URLS[nombre]

    def obtener_todos():
        return solicitar("GET", url)

    def obtener_por_id(id):
        return solicitar("GET", f"{url}/{id}")

    def crear(datos):
        return solicitar("POST", url, datos)

    def actualizar(id, datos):
        return solicitar("PUT", f"{url}/{id}", datos)

    def eliminar(id):
        return solicitar("DELETE", f"{url}/{id}")

    return obtener_todos, obtener_por_id, crear, actualizar, eliminar