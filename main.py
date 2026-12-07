from blog.datos import posts, etiquetas_blog
from blog.menu import mostrar_menu
from blog.operaciones import listar_posts, buscar_por_titulo, filtrar_por_tag
from blog.validaciones import validar_post


if __name__ == "__main__":
    while True:
        opcion = mostrar_menu()

        if opcion == "1":
            listar_posts(posts)

        elif opcion == "2":
            termino = input("Ingresa el término a buscar en el título: ")
            buscar_por_titulo(posts, termino)

        elif opcion == "3":
            print(f"Tags disponibles: {', '.join(sorted(etiquetas_blog))}")
            tag = input("Ingresa el tag a filtrar: ")
            filtrar_por_tag(posts, tag)

        elif opcion == "4":
            print("\n--- VALIDACIÓN DE POSTS ---")
            for post in posts:
                resultado = validar_post(post)
                print(f"Post {post.get('id', '?')}: {resultado}")

        elif opcion == "5":
            print("\n¡Gracias por usar el blog de Ramiro Labato! Hasta luego.")
            break

        else:
            print("Error: Por favor, elige una opción entre 1 y 5.")
