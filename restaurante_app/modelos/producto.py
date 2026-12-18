# Clase Producto: representa un plato, bebida o postre del restaurante.

class Producto:

    def __init__(self, nombre, categoria, precio):
        # Datos de cada producto
        self.nombre = nombre          # Nombre del producto
        self.categoria = categoria    # Plato, bebida o postre
        self.precio = precio          # Precio en dólares

    def mostrar_informacion(self):
        # Devuelve los datos del producto en un solo texto
        return (f"Producto: {self.nombre} | Categoría: {self.categoria} "
                f"| Precio: ${self.precio:.2f}")

    def __str__(self):
        # Texto que sale cuando se usa print(producto)
        return f"{self.nombre} (${self.precio:.2f})"
