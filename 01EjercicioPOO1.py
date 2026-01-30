class Persona:
    def __init__(this, nombre="", edad=0):
        this._nombre = nombre
        this._edad = edad

    def get_nombre(this):
        return this._nombre

    def set_nombre(this, nombre):
        this._nombre = nombre

    def get_edad(this):
        return this._edad
    def set_edad(this, edad):
        this.__edad = edad

    def mostrar(this):
        print("Nombre:", this._nombre)
        print("Edad:", this._edad)

    def es_mayor_de_edad(this):
        return this._edad >= 18

    def mostrarnombresinthis():
        print(nombre)

    def mostraredadsinthis():
        print(edad)

nombre = input("Introduce el nombre: ")
edad = float(input("Introduce la edad: "))

persona1 = Persona()

persona1.mostrar()

if persona1.es_mayor_de_edad():
    print("Es mayor de edad")
else:
    print("No es mayor de edad")

## --------------------------------------------------------------------------------------------

nombre2 = input("Introduce el nombre: ")
edad2 = float(input("Introduce la edad: "))

persona2 = Persona(nombre2, edad2)

print("Nombre, " + persona2.get_nombre() + ", Edad: " + persona2.get_edad())

if persona2.es_mayor_de_edad():
    print("Es mayor de edad")
else:
    print("No es mayor de edad")