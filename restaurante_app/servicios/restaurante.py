# Clase Restaurante: guarda y muestra los productos y clientes.

class Restaurante:

    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []   # Lista de productos
        self.clientes = []    # Lista de clientes

    def agregar_producto(self, producto):
        # Agrega un producto a la lista
        self.productos.append(producto)

    def agregar_cliente(self, cliente):
        # Agrega un cliente a la lista
        self.clientes.append(cliente)

    def mostrar_productos(self):
        # Recorre la lista y muestra cada producto
        for producto in self.productos:
            print(producto.mostrar_informacion())

    def mostrar_clientes(self):
        # Recorre la lista y muestra cada cliente
        for cliente in self.clientes:
            print(cliente.mostrar_informacion())

    def __str__(self):
        # Resumen del restaurante
        return (f"{self.nombre}: {len(self.productos)} productos y "
                f"{len(self.clientes)} clientes registrados")
