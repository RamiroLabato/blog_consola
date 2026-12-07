from blog.datos import estados_post


def validar_post(post):
    claves_obligatorias = {"id", "titulo", "contenido", "autor", "tags", "estado"}

    if not isinstance(post, dict):
        return "error - no es un diccionario"

    if not claves_obligatorias.issubset(post.keys()):
        return "error - faltan claves obligatorias"

    if not post["titulo"].strip():
        return "error - el título está vacío"

    if not post["contenido"].strip():
        return "error - el contenido está vacío"

    if not isinstance(post["autor"], dict) or not post["autor"].get("nombre", "").strip():
        return "error - autor inválido o sin nombre"

    if not isinstance(post["tags"], list):
        return "error - 'tags' debe ser una lista"

    if post["estado"] not in estados_post:
        return f"error - estado '{post['estado']}' no válido"

    return "válido"