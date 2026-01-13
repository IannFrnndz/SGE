kms_recorridos = float(input("Ingrese los kilómetros recorridos: "))
litros_consumidos = float(input("Ingrese los litros consumidos: "))

consumo_medio = (litros_consumidos / kms_recorridos) * 100

print("El consumo medio es:", consumo_medio)