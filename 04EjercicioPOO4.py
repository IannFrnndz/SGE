"""
4.- Vamos a crear un procedimiento para registrar el kilometraje Inicial y final
que una empresa de renta de Vehículos.
Crear una clase coche con los atributos:
*** marca, modelo, matricula, km

con los métodos:
__init__ como constructor
km_entrega del vehículo
mostrar por pantalla los datos iniciales y finales mediante un diccionario __dict__

"""

class Coche:
    def __init__(self, marca, modelo, matricula, km_inicial):
        self._marca = marca
        self._modelo = modelo
        self._matricula = matricula
        self._km_inicial = km_inicial
        self._km_final = km_inicial  # Inicialmente igual al km inicial

    def km_entrega(self, km_final):
        self._km_final = km_final

    def mostrar_datos(self):
        return {
            "Marca": self._marca,
            "Modelo": self._modelo,
            "Matrícula": self._matricula,
            "Kilometraje Inicial": self._km_inicial,
            "Kilometraje Final": self._km_final
        }
marca = input("Ingrese la marca del coche: ")
modelo = input("Ingrese el modelo del coche: ")
matricula = input("Ingrese la matrícula del coche: ")
km_inicial = float(input("Ingrese el kilometraje inicial del coche: "))
coche = Coche(marca, modelo, matricula, km_inicial)
km_final = float(input("Ingrese el kilometraje final del coche: "))
coche.km_entrega(km_final)
print(coche.mostrar_datos())
