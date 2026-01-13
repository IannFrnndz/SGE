# Escribe uina funcion para convertir un grado celsius a fahrenheit

def celsius_a_fahrenheit(grados_celsius):
    return(grados_celsius * 9/5) + 32

celcius_usuario = float(input("Introduce los grados celsius a convertir: "))

resultado = celsius_a_fahrenheit(celcius_usuario)

print("La temperatura en Fahrenheit es:", resultado)