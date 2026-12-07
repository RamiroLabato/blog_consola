# Blog por Consola - Ramiro Labato

Sistema de consola en Python para listar, buscar, filtrar y validar publicaciones de un blog, organizado en módulos y paquetes.

## Ejecución

Desde la carpeta raíz (`blog_consola/`), ejecutar:

```
python main.py
```

## Estructura

* `main.py`: Archivo principal que inicia el programa.
* `blog/__init__.py`: Define a `blog` como un paquete de Python.
* `blog/datos.py`: Contiene los datos del autor, estados, etiquetas y posts.
* `blog/menu.py`: Muestra el menú y captura la opción del usuario.
* `blog/operaciones.py`: Funciones para listar, buscar por título y filtrar por tag.
* `blog/validaciones.py`: Reglas para validar la estructura de cada post.
