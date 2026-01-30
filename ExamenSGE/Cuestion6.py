dias = 30
promedios_dias = []

for dia in range(dias):
    print("\nDia " + str(dia) + ":")
    
    ventas = []
    
    while True:
        producto = input("Nombre del producto (fin para terminar el dia): ")
        
        if producto.lower() == "fin":
            break
        
        if producto == "":
            print("El nombre del producto no puede estar vacio")
            continue
        
        while True:
            precio = float(input("Precio del producto: "))
            if precio <= 0:
                print("El precio debe ser mayor que 0")
            else:
                break

        ventas.append(precio)
    
    if len(ventas) == 0:
        promedio = 0
        print("No se registraron ventas este dia")
    else:
        promedio = sum(ventas) / len(ventas)
    
    promedios_dias.append(promedio)
    print("Promedio del dia", dia, ":", promedio)


mayor_promedio = max(promedios_dias)
menor_promedio = min(promedios_dias)
dia_mayor_promedio = promedios_dias.index(mayor_promedio) + 1

print("\nResumen del mes")
print("Dia con mayor promedio:", dia_mayor_promedio)
print("Promedio mas bajo:", menor_promedio)
print("Promedio mas alto:", mayor_promedio)