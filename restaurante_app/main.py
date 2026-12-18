# Archivo principal: aquí se crean los objetos y se muestra la información.

# Importamos las clases de las otras carpetas
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Creamos los productos
producto1 = Producto("Encebollado", "Plato", 4.50)
producto2 = Producto("Jugo de naranja", "Bebida", 1.75)
producto3 = Producto("Tres leches", "Postre", 2.80)

# Creamos los clientes
cliente1 = Cliente("María Torres", "0991234567", 4)
cliente2 = Cliente("Luis Paredes", "0987654321", 7)

# Creamos el restaurante
restaurante = Restaurante("El Buen Sabor")

# Agregamos los productos y clientes al restaurante
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_producto(producto3)
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

# Mostramos la información en consola
print(f"=== {restaurante.nombre.upper()} ===")
print("\n--- PRODUCTOS REGISTRADOS ---")
restaurante.mostrar_productos()
print("\n--- CLIENTES REGISTRADOS ---")
restaurante.mostrar_clientes()
print("\n--- RESUMEN ---")
print(restaurante)
print(producto1)   # Usa el __str__ de Producto
print(cliente1)    # Usa el __str__ de Cliente
