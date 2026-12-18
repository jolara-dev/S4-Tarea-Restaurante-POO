# Clase Cliente: representa a una persona que va al restaurante.

class Cliente:

    def __init__(self, nombre, telefono, mesa):
        # Datos de cada cliente
        self.nombre = nombre        # Nombre del cliente
        self.telefono = telefono    # Número de teléfono
        self.mesa = mesa            # Mesa asignada

    def mostrar_informacion(self):
        # Devuelve los datos del cliente en un solo texto
        return (f"Cliente: {self.nombre} | Teléfono: {self.telefono} "
                f"| Mesa: {self.mesa}")

    def __str__(self):
        # Texto que sale cuando se usa print(cliente)
        return f"{self.nombre} (mesa {self.mesa})"
