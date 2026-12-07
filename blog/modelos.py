class Autor:
    def __init__(self, nombre, bio, especialidad="", redes_sociales=[]):
        self.nombre = nombre
        self.bio = bio
        self.especialidad = especialidad
        self.redes_sociales = redes_sociales

    def a_diccionario(self):
        return {
            "nombre": self.nombre,
            "bio": self.bio,
            "especialidad": self.especialidad,
            "redes_sociales": self.redes_sociales
        }

    @classmethod
    def desde_diccionario(cls, datos):
        return cls(
            datos["nombre"],
            datos["bio"],
            datos.get("especialidad", ""),
            datos.get("redes_sociales", [])
        )


class Post:
    def __init__(self, id, titulo, contenido, autor, tags=[], estado="borrador"):
        self.id = id
        self.titulo = titulo
        self.contenido = contenido
        self.autor = autor
        self.tags = tags
        self.estado = estado

    def a_diccionario(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "contenido": self.contenido,
            "autor": self.autor.a_diccionario(),
            "tags": self.tags,
            "estado": self.estado
        }

    @classmethod
    def desde_diccionario(cls, datos):
        autor = Autor.desde_diccionario(datos["autor"])
        return cls(
            datos["id"],
            datos["titulo"],
            datos["contenido"],
            autor,
            datos.get("tags", []),
            datos.get("estado", "borrador")
        )


class Blog:
    def __init__(self, posts=[]):
        self.posts = posts

    def obtener_todos(self):
        return self.posts

    def crear_post(self, titulo, contenido, autor, tags=[], estado="borrador"):
        nuevo_id = len(self.posts) + 1
        nuevo_post = Post(nuevo_id, titulo, contenido, autor, tags, estado)
        self.posts.append(nuevo_post)
        return nuevo_post

    def listar_posts(self):
        print("\n--- TODOS LOS POSTS ---")
        for post in self.posts:
            print(f"- {post.titulo} | Autor: {post.autor.nombre} | Estado: {post.estado}")

    def buscar_por_titulo(self, termino):
        termino = termino.lower()
        return [p for p in self.posts if termino in p.titulo.lower()]

    def filtrar_por_tag(self, tag):
        tag = tag.lower()
        return [p for p in self.posts if tag in [t.lower() for t in p.tags]]

    def validar_posts(self):
        estados_validos = ("borrador", "publicado", "archivado")
        print("\n--- VALIDACIÓN DE POSTS ---")
        for post in self.posts:
            if not post.titulo.strip():
                print(f"Post {post.id}: error - título vacío")
            elif not post.contenido.strip():
                print(f"Post {post.id}: error - contenido vacío")
            elif not isinstance(post.autor, Autor) or not post.autor.nombre.strip():
                print(f"Post {post.id}: error - autor inválido")
            elif not isinstance(post.tags, list):
                print(f"Post {post.id}: error - 'tags' debe ser una lista")
            elif post.estado not in estados_validos:
                print(f"Post {post.id}: error - estado '{post.estado}' no válido")
            else:
                print(f"Post {post.id}: válido")
