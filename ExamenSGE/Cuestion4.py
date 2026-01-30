# crea un sistema que permita registrar pedidos 
#cada pedido tiene  un numero de pedido, nombre del cliente, lista de productos  e importe total
# clase pedido, funcion que calcule el total aplicando IVA del 21%
#mostrar resumen final de todos los pedidos realizados 
class Pedido:
    def __init__(self, numero_pedido, nombre_cliente):
        self.numero_pedido = numero_pedido
        self.nombre_cliente = nombre_cliente
        self.productos = []
        self.importe_total = 0.0

    def agregar_producto(self, nombre_producto, precio):
        self.productos.append((nombre_producto, precio))
        self.importe_total += precio

    def calcular_total_con_iva(self):
        iva = 0.21
        return self.importe_total * (1 + iva)

    def resumen_pedido(self):
        print(f"\nResumen del Pedido Nº: {self.numero_pedido}")
        print(f"Cliente: {self.nombre_cliente}")
        print("Productos:")
        for producto, precio in self.productos:
            print(f" - {producto}: {precio}€")
        print(f"Importe total (con IVA): {self.calcular_total_con_iva():.2f}€")


pedidos = []

while True:
    numero_pedido = input("Ingrese el número de pedido (salir= finalizar): ")
    if numero_pedido.lower() == 'salir':
        break

    nombre_cliente = input("Ingrese el nombre del cliente: ")
    pedido = Pedido(numero_pedido, nombre_cliente)
    print("----------------")

    while True:
        nombre_producto = input("Ingrese el nombre del producto (salir= finalizar): ")
        if nombre_producto.lower() == 'salir':
            break
        precio = float(input(f"Ingrese el precio de {nombre_producto}: "))
        pedido.agregar_producto(nombre_producto, precio)
        print("----------------")

    pedidos.append(pedido)

for pedido in pedidos:
    pedido.resumen_pedido()
