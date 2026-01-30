# sistema de gestion de productos que permite registrar varios productos, actualizar l stock y mostrar productos con stock bajo,
# cada producto tendra codigo, nombre, precio, stock
class Producto:
    def __init__(self, codigo, nombre, precio, stock):
        self._codigo = codigo
        self._nombre = nombre
        self._precio = precio
        self._stock = stock

    def actualizar_stock(self, cantidad):
        self._stock += cantidad

    def mostrar_producto(self):
        return {
            "Código": self._codigo,
            "Nombre": self._nombre,
            "Precio": self._precio,
            "Stock": self._stock
        }
    def menu():
        print("1. Registrar Producto")
        print("2. Actualizar Stock")
        print("3. Mostrar Productos con Stock Bajo")
        print("4. Salir")
    


productos = []
while True:
    Producto.menu()

    opcion = input("Seleccione una opción: ")
    if opcion == '1':
        codigo = input("Ingrese el código del producto: ")
        nombre = input("Ingrese el nombre del producto: ")
        precio = float(input("Ingrese el precio del producto: "))
        stock = int(input("Ingrese el stock inicial del producto: "))
        producto = Producto(codigo, nombre, precio, stock)
        productos.append(producto)
        print("Producto registrado exitosamente.")

    elif opcion == '2':
        codigo = input("Ingrese el código del producto a actualizar: ")
        cantidad = int(input("Ingrese la cantidad a agregar al stock: "))
        for producto in productos:
            if producto._codigo == codigo:
                producto.actualizar_stock(cantidad)
                print("Stock actualizado exitosamente.")
                break
        else:
            print("Producto no encontrado.")
            
    elif opcion == '3':
        print("Productos con stock bajo:")
        for producto in productos:
            if producto._stock < 5:
                print(producto.mostrar_producto())
    elif opcion == '4':
        print("Saliendo del programa.")
        break
    else:
        print("Opción no válida. Intente nuevamente.")
