from auxiliares.urls import URLS
from negocio.cliente_api import solicitar

URL = URLS["comments"]


def obtener_todos():
    return solicitar("GET", URL)


def obtener_por_id(id):
    return solicitar("GET", f"{URL}/{id}")


def crear(datos):
    return solicitar("POST", URL, datos)


def actualizar(id, datos):
    return solicitar("PUT", f"{URL}/{id}", datos)


def eliminar(id):
    return solicitar("DELETE", f"{URL}/{id}")
