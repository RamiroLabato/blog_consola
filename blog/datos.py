import json
import os
from blog.modelos import Post

ARCHIVO_JSON = "posts.json"

perfil_autor = {
    "nombre": "Ramiro Labato",
    "bio": "Sommelier",
    "especialidad": "Carnes y vinos",
    "redes_sociales": ["@rami_sommelier", "@rami_carneyvinos"]
}

etiquetas_blog = {
    "Carnes", "Cortes", "Blend", "Malbec",
    "Cabernet Sauvignon", "Vinos", "Sommelier", "Maridaje"
}

posts_iniciales = [
    {
        "id": 1,
        "titulo": "Primeros pasos como Sommelier de carnes",
        "contenido": "En este post, exploraremos los fundamentos de la cata de carnes.",
        "autor": perfil_autor,
        "tags": ["Carnes", "Cortes"],
        "estado": "publicado"
    },
    {
        "id": 2,
        "titulo": "Explorando el mundo de carnes y vinos",
        "contenido": "Descubre cómo maridar carnes con diferentes tipos de vinos.",
        "autor": perfil_autor,
        "tags": ["Carnes", "Vinos", "Maridaje"],
        "estado": "borrador"
    },
    {
        "id": 3,
        "titulo": "Organizando tipos de vinos y sus características",
        "contenido": "Una guía para clasificar y entender los distintos tipos de vinos.",
        "autor": perfil_autor,
        "tags": ["Vinos", "Malbec", "Cabernet Sauvignon"],
        "estado": "archivado"
    },
    {
        "id": 4,
        "titulo": "Mejores lugares para conseguir experiencias",
        "contenido": "Una guia con los mejores restaurantes y bares para disfrutar de experiencias únicas.",
        "autor": perfil_autor,
        "tags": ["Restaurantes", "Bares", "Experiencias"],
        "estado": "`pendiente`"
    }
]


def guardar_posts(lista_posts):
    datos = [post.a_diccionario() for post in lista_posts]
    with open(ARCHIVO_JSON, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)


def cargar_posts():
    if not os.path.exists(ARCHIVO_JSON):
        posts = [Post.desde_diccionario(p) for p in posts_iniciales]
        guardar_posts(posts)
        return posts

    try:
        with open(ARCHIVO_JSON, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)
            return [Post.desde_diccionario(d) for d in datos]
    except Exception:
        print("Advertencia: posts.json vacío o con errores. Iniciando lista vacía.")
        return []
