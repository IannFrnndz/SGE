"""
3.- Crear una clase libro atributos:
*** titulo, autor, editorial, año de publicación

Métodos:
Constructor para inicializar los atributos

Determinar si el libro es del año 2020 hacia atrás debe indicar que es antiguo
si es del 2020 hasta la fecha actual, debe ejecutarse hasta que encuentre la editorial "Espanola"
datos deben ser solicitados por terminal.
"""

class Libro:
    def __init__(self, titulo, autor, editorial, publicacion):
        self._titulo = titulo
        self._autor= autor
        self._editorial = editorial
        self._publicacion = publicacion
    def antiguedad(self):
        if self._publicacion <= 2020:
            return f"El libro '{self._titulo}' es antiguo."
        else:
            return f"El libro '{self._titulo}' no es antiguo."
    def verificar_editorial(self):
        if self._editorial.lower() == "espanola":
            return f"La editorial del libro '{self._titulo}' es Española."
        else:
            return f"La editorial del libro '{self._titulo}' no es Española."
libro_titulo = input("Ingrese el título del libro: ")
libro_autor = input("Ingrese el autor del libro: ")
libro_editorial = input("Ingrese la editorial del libro: ")
libro_publicacion = int(input("Ingrese el año de publicación del libro: "))
libro = Libro(libro_titulo, libro_autor, libro_editorial, libro_publicacion)
print(libro.antiguedad())
print(libro.verificar_editorial())
