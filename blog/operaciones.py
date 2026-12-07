def listar_posts(lista):
    print("\n--- TODOS LOS POSTS ---")
    for post in lista:
        titulo = post.get("titulo", "[Sin título]")
        autor = post["autor"].get("nombre", "Desconocido")
        estado = post.get("estado", "Sin estado")
        print(f"- {titulo} | Autor: {autor} | Estado: {estado}")


def buscar_por_titulo(lista, termino):
    termino = termino.lower()
    print(f"\n--- RESULTADOS DE BÚSQUEDA ---")
    for post in lista:
        if termino in post["titulo"].lower():
            autor = post["autor"].get("nombre", "Desconocido")
            print(f"- {post['titulo']} | Autor: {autor} | Estado: {post['estado']}")


def filtrar_por_tag(lista, tag):
    tag = tag.lower()
    print(f"\n--- POSTS CON TAG '{tag}' ---")
    for post in lista:
        tags_minuscula = [t.lower() for t in post["tags"]]
        if tag in tags_minuscula:
            autor = post["autor"].get("nombre", "Desconocido")
            print(f"- {post['titulo']} | Autor: {autor} | Estado: {post['estado']}")
