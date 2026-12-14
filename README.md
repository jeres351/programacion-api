# Proyecto API JSONPlaceholder

Aplicación de consola desarrollada en Python para consumir la API pública JSONPlaceholder y practicar solicitudes HTTP y operaciones CRUD.

## Requisitos

- Python 3
- requests
- prettytable
- Conexión a Internet

## Instalación
```

### 1. Crear un entorno virtual

``` en  powershell o bash

python -m venv .venv
```

### 3. Activar el entorno virtual

**Linux:**

```bash
source .venv/bin/activate
```

**Windows 11 - PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

**Windows 11 - CMD:**

```cmd
.venv\Scripts\activate.bat
```

### 4. Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

## Ejecución

Desde la carpeta raíz del proyecto y con el entorno virtual activado:

```bash
python main.py
```

## Recursos disponibles

La aplicación permite consultar y gestionar los siguientes recursos de JSONPlaceholder:

- Posts
- Comments
- Albums
- Photos
- Todos
- Users

Cada recurso dispone de las siguientes operaciones:

| Método | Funcionalidad |
|---|---|
| GET | Consultar todos los registros |
| GET por ID | Consultar un registro específico |
| POST | Crear un registro |
| PUT | Actualizar un registro |
| DELETE | Eliminar un registro |

## Estructura del proyecto

```text
programacion-api/
├── auxiliares/
│   ├── __init__.py
│   ├── menus.py
│   └── urls.py
├── negocio/
│   ├── __init__.py
│   ├── cliente_api.py
│   ├── negocio_posts.py
│   ├── negocio_comments.py
│   ├── negocio_albums.py
│   ├── negocio_photos.py
│   ├── negocio_todos.py
│   └── negocio_users.py
├── presentacion/
│   ├── __init__.py
│   ├── menu_api.py
│   ├── presentacion_posts.py
│   ├── presentacion_comments.py
│   ├── presentacion_albums.py
│   ├── presentacion_photos.py
│   ├── presentacion_todos.py
│   └── presentacion_users.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

### Descripción de los directorios

- **auxiliares:** contiene las URLs de la API y las opciones de los menús.
- **negocio:** contiene las operaciones de cada recurso y la lógica de comunicación con la API.
- **cliente_api.py:** centraliza las solicitudes HTTP y el manejo de las respuestas.
- **presentacion:** contiene los menús, la interacción con el usuario y la visualización de resultados.
- **main.py:** punto de entrada de la aplicación.

## Manejo de respuestas HTTP

Se consideran exitosas las respuestas cuyo código HTTP está entre 200 y 299.

La aplicación también contempla el manejo de errores HTTP y excepciones durante las solicitudes.

## Consideraciones sobre JSONPlaceholder

JSONPlaceholder es una API pública de demostración.

Las operaciones POST, PUT y DELETE devuelven respuestas simuladas, pero los cambios no se guardan permanentemente en el servidor.

## Dependencias

Las dependencias del proyecto se encuentran en el archivo `requirements.txt`.
