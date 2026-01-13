cap = float(input("Cual es su capital inicial?: "))

interes = float(input("Cual es el interes anual (en porcentaje)?: "))

anos = int(input("Cuantos años llevas: "))

cap_final = cap * (1+interes/100)**anos

print("El capital final es:", cap_final)

