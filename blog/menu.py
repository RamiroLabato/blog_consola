from blog.modelos import Autor
from blog.datos import perfil_autor


def mostrar_menu():
    print("\n--- MENU DEL BLOG ---")
    print("1. Ver todos los posts")
    print("2. Buscar por titulo")
    print("3. Filtrar por tag")
    print("4. Crear nuevo post")
    print("5. Validar posts")
    print("6. Guardar posts en JSON")
    print("7. Salir")

    return input("\nElige una opción (1-7): ").strip()


def pedir_datos_post():
    print("\n--- NUEVO POST ---")
    titulo = input("Título: ").strip()
    contenido = input("Contenido: ").strip()
    tags_input = input("Tags separados por coma: ").strip()
    tags = [t.strip() for t in tags_input.split(",") if t.strip()]
    estado = input("Estado (borrador/publicado/archivado): ").strip().lower() or "borrador"

    autor = Autor.desde_diccionario(perfil_autor)
    return titulo, contenido, autor, tags, estado
