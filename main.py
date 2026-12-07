from blog.modelos import Blog
from blog.datos import cargar_posts, guardar_posts, etiquetas_blog
from blog.menu import mostrar_menu, pedir_datos_post


if __name__ == "__main__":
    blog = Blog(cargar_posts())

    while True:
        opcion = mostrar_menu()

        if opcion == "1":
            blog.listar_posts()

        elif opcion == "2":
            termino = input("Ingresa el término a buscar: ")
            encontrados = blog.buscar_por_titulo(termino)
            for p in encontrados:
                print(f"- {p.titulo} | Autor: {p.autor.nombre} | Estado: {p.estado}")

        elif opcion == "3":
            print(f"Tags disponibles: {', '.join(sorted(etiquetas_blog))}")
            tag = input("Ingresa el tag a filtrar: ")
            filtrados = blog.filtrar_por_tag(tag)
            for p in filtrados:
                print(f"- {p.titulo} | Autor: {p.autor.nombre} | Estado: {p.estado}")

        elif opcion == "4":
            titulo, contenido, autor, tags, estado = pedir_datos_post()
            nuevo = blog.crear_post(titulo, contenido, autor, tags, estado)
            guardar_posts(blog.obtener_todos())
            print(f"Post '{nuevo.titulo}' creado y guardado.")

        elif opcion == "5":
            blog.validar_posts()

        elif opcion == "6":
            guardar_posts(blog.obtener_todos())
            print("Posts guardados en posts.json.")

        elif opcion == "7":
            guardar_posts(blog.obtener_todos())
            print("\n¡Gracias por usar el blog de Ramiro Labato! Hasta luego.")
            break

        else:
            print("Error: Elige una opción entre 1 y 7.")
