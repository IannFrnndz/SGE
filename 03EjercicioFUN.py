# Escribe una función para calcular el volumen de un cilindro.
# La unidad de medida debe ser el cm. Si está en otra unidad de medida
# (metro, decímetro o milímetro debe realizar la conversión).
# Expresar el Resultado en Centímetros.
import math
def volumen_cilindro():
    radio = float(input("Introduce el radio del cilindro: "))
    altura = float(input("Introduce la altura del cilindro: "))
    return math.pi * (radio ** 2) * altura


print("El volumen del cilindro es:", volumen_cilindro(), "cm³")

