# Blog por Consola - Ramiro Labato

Sistema de consola en Python para listar, buscar, filtrar y validar publicaciones de un blog, organizado en módulos y paquetes.

## Ejecución

Desde la carpeta raíz (`blog_consola/`), ejecutar:

```
py main.py
```

## Estructura

* `main.py`: Archivo principal que inicia el programa.
* `blog/__init__.py`: Define a `blog` como un paquete de Python.
* `blog/datos.py`: Contiene los datos del autor, estados, etiquetas y posts.
* `blog/menu.py`: Muestra el menú y captura la opción del usuario.
* `blog/modelos.py`: Define las clases principales del sistema (`Autor`, `Post` y `Blog`)
* `blog/operaciones.py`: Funciones para listar, buscar por título y filtrar por tag.
* `blog/validaciones.py`: Reglas para validar la estructura de cada post.

## Clases principales (`blog/modelos.py`)

* `Autor`: Representa al autor del blog (`nombre`, `bio`, `especialidad`, `redes_sociales`).
* `Post`: Representa cada publicación (`id`, `titulo`, `contenido`, `autor`, `tags`, `estado`), vinculando una instancia de `Autor`.
* `Blog`: Centraliza la lista de objetos `Post` y sus métodos para listar, buscar, filtrar, crear y validar publicaciones.

## Persistencia con `posts.json` (`blog/datos.py`)

* Carga: Al iniciar el programa, `cargar_posts()` lee `posts.json` y convierte cada diccionario en un objeto `Post` (con su `Autor` anidado) usando `desde_diccionario()`. Si el archivo no existe o tiene errores, el programa inicia sin cerrarse.
* Guardado: Al crear un post o guardar desde el menú, `guardar_posts()` convierte los objetos a diccionarios con `a_diccionario()` y los escribe en `posts.json`.
