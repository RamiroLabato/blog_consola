perfil_autor = {
    "nombre": "Ramiro Labato",
    "bio": "Sommelier",
    "especialidad": "Carnes y vinos",
    "redes_sociales": ["@rami_sommelier", "@rami_carneyvinos"]
}
estados_post = ("borrador", "publicado", "archivado")
etiquetas_blog = {"Carnes", "Cortes", "Carnes", "Blend", "Malbec", "Cabernet Sauvignon", "Vinos", "Sommelier", "Maridaje"}
posts = [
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
