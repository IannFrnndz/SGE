salario= float(input("Ingrese el salario del empleado: "))

if salario > 1000:
    salario_nuevo = salario * 1.10
    print("El salario del empleado es", salario_nuevo)
else:
    print("El salario del empleado es", salario)
