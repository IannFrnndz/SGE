"""
simulacro de  cajero automatico 
debemos poder consultrar saldo, ingresar dinero y retirar dinero
clase cuentaBancaria, validadr que no se pueda retirar mas dinero del que hay en la cuenta
un menu para gestionar las opciones
"""

class CuentaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self._titular = titular
        self._saldo = saldo_inicial

    def consultar_saldo(self):
        return self._saldo

    def ingresar_dinero(self, cantidad):
        if cantidad > 0:
            self._saldo += cantidad
            print(f"Se han ingresado {cantidad}€. Nuevo saldo: {self._saldo}€")
        else:
            print("La cantidad a ingresar debe ser positiva.")

    def retirar_dinero(self, cantidad):
        if cantidad > self._saldo:
            print("No hay suficiente saldo para retirar esa cantidad.")
        elif cantidad <= 0:
            print("La cantidad a retirar debe ser positiva.")
        else:
            self._saldo -= cantidad
            print(f"Se han retirado {cantidad}€. Nuevo saldo: {self._saldo}€")

    def menu(self):
        print("\n--- Cajero Automático ---")
        print("1. Consultar saldo")
        print("2. Ingresar dinero")
        print("3. Retirar dinero")
        print("4. Salir")

usuario = input("Ingrese el nombre del titular de la cuenta: ")
cuenta = CuentaBancaria(usuario, 0) 
while True:
    
    cuenta.menu()
    opcion = input("Seleccione una opción (1-4): ")

    if opcion == '1':
        print(f"Saldo actual: {cuenta.consultar_saldo()}€")
    elif opcion == '2':
        cantidad = float(input("Ingrese la cantidad a ingresar: "))
        cuenta.ingresar_dinero(cantidad)
    elif opcion == '3':
        cantidad = float(input("Ingrese la cantidad a retirar: "))
        cuenta.retirar_dinero(cantidad)
    elif opcion == '4':
        print("Saliendo")
        break
    else:
        print("Opción no válida. Por favor, seleccione una opción del 1 al 4.")