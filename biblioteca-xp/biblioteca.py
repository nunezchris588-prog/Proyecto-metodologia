class Biblioteca:
    def init(self):
        self.libros = {}

    def agregar_libro(self, codigo, titulo):
        if codigo in self.libros:
            raise ValueError("El libro ya existe")
        self.libros[codigo] = {"titulo": titulo, "prestado_a": None}

    def prestar(self, codigo, persona):
        if codigo not in self.libros:
            raise ValueError("El libro no existe")
        if self.libros[codigo]["prestado_a"] is not None:
            raise ValueError("El libro ya está prestado")
        self.libros[codigo]["prestado_a"] = persona

    def esta_prestado(self, codigo):
        if codigo not in self.libros:
            raise ValueError("El libro no existe")
        return self.libros[codigo]["prestado_a"] is not None
    pass

