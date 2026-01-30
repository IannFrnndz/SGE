"""""
5.- Crear una clase llamada Persona.
con los atributos: nombre, edad

** Un constructor, donde los datos pueden estar vacíos.
** Los setters y getters

para cada uno de los atributos.
*mostrar(): Muestra los datos de la persona.
*es_mayor_de_edad(): Devuelve el valor lógico
indicando si es mayor de edad.
Debe solicitar los datos por la terminal.
"""

class Persona:
    def __init__(self, nombre="", edad=0):
        self._nombre = nombre
        self._edad = edad
    def getNombre(self):
        return self._nombre
    def setNombre(self, nombre):
        self._nombre = nombre
    def getEdad(self):
        return self._edad
    def setEdad(self,edad):
        self._edad = edad
    def mostrar(self):
        print(f"Nombre: {self._nombre}, Edad: {self._edad}")
    def esMayorDeEdad(self):
        return self._edad >= 18
    
nombre = str(input("Ingrese su nombre: "))
edad = int(input("Ingrese su edad: "))

persona = Persona(nombre, edad)
if persona.esMayorDeEdad():
        print(f"{nombre} es mayor de edad.")
else:
        print(f"{nombre} no es mayor de edad.")
        
persona.mostrar()

    
