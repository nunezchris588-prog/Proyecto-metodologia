class Biblioteca:

    def __init__(self):
        self.libros = {}

    def agregar_libro(self, codigo, titulo):
        if codigo in self.libros:
            raise ValueError("El libro ya existe")

        self.libros[codigo] = {
            "titulo": titulo,
            "prestado_a": None
        }

    def prestar(self, codigo, persona):
        libro = self._buscar_libro(codigo)

        if libro["prestado_a"] is not None:
            raise ValueError("El libro ya está prestado")

        libro["prestado_a"] = persona

    def esta_prestado(self, codigo):
        libro = self._buscar_libro(codigo)
        return libro["prestado_a"] is not None

    def devolver(self, codigo):
        libro = self._buscar_libro(codigo)

        if libro["prestado_a"] is None:
            raise ValueError("El libro no está prestado")

        libro["prestado_a"] = None

    def listar_prestamos(self):
        return [
            (codigo, datos["titulo"], datos["prestado_a"])
            for codigo, datos in self.libros.items()
            if datos["prestado_a"] is not None
        ]

    def _buscar_libro(self, codigo):
        if codigo not in self.libros:
            raise ValueError("El libro no existe")

        return self.libros[codigo]

