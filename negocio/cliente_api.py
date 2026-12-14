import requests


def solicitar(metodo, url, datos=None):
    try:
        respuesta = requests.request(
            metodo, url, json=datos, timeout=10
        )

        if 200 <= respuesta.status_code < 300:
            if not respuesta.content:
                return True, {
                    "mensaje": "Operación realizada correctamente."
                }

            try:
                return True, respuesta.json()
            except ValueError:
                return True, {"respuesta": respuesta.text}

        return False, {
            "error": f"HTTP {respuesta.status_code}",
            "detalle": respuesta.text[:500]
        }

    except requests.RequestException as error:
        return False, {"error": str(error)}
