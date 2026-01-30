
"""
2.- Crear una clase Rectangulo con los siguientes atributos:
   Base: base del rectángulo
   altura: alttura del rectángulo

La clase debe tener los siguientes métodos:
 ** __init__ (self, base, altura): Inicializa los atributos de la clase
 ** calcular_area(self): Calcula y devuelve el área del rectangulo
 ** calcular_perimetro(self): Calcula y devuelve el perímetro del rectangulo
 Los datos deben ser dados por el Usuario en la terminal.

"""

class Rectangulo:
    def __init__(self,base,altura):
        self._base = base
        self._altura = altura
        
    def calcularArea(self):
        return self._base * self._altura
    def calcularPerimetro(self):
        return 2 * (self._base + self._altura)
    
base = float(input("Ingrese la base del rectángulo: "))
altura = float(input("Ingrese la altura del rectángulo: "))

rectangulo = Rectangulo(base, altura)

print("El área del rectángulo es:", rectangulo.calcularArea())
print("El perímetro del rectángulo es:", rectangulo.calcularPerimetro())
