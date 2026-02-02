class Persona:
    def __init__(self, nombre="", edad=None):
        self.__nombre = nombre
        self.__edad = edad

    # Getter y Setter para nombre
    def get_nombre(self):
        return self.__nombre

    def set_nombre(self, nombre):
        self.__nombre = nombre

    # Getter y Setter para edad
    def get_edad(self):
        return self.__edad

    def set_edad(self, edad):
        self.__edad = edad

    # Muestra los datos de la persona
    def mostrar(self):
        print(f"Nombre: {self.__nombre}")
        print(f"Edad: {self.__edad}")

    # Devuelve True si es mayor de edad
    def esMayorDeEdad(self):
        return self.__edad is not None and self.__edad >= 18


p = Persona()
p.set_nombre("Juan")
p.set_edad(20)

p.mostrar()

if p.esMayorDeEdad():
    print("Es mayor de edad")
else:
    print("No es mayor de edad")
