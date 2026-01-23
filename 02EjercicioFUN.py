# Escribe por pantalla una funcion que pida por pantalla la distancia y la velocidad de un movil para calcular el tiempo de viaje



def calcular_tiempo():
    velocidad = float(input("Introduce la velocidad del movil (en km/h): "))
    distancia = float(input("Introduce la distancia a recorrer (en km): "))
    return distancia / velocidad
    

print("El tiempo de viaje es:", calcular_tiempo(), "horas")
