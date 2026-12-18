# Restaurante App

- **Estudiante:** Jhonny Marcelo Lara Méndez
- **Asignatura:** Programación Orientada a Objetos
- **Tarea:** Semana 4

## Descripción

Es un sistema básico de un restaurante hecho en Python con Programación Orientada a Objetos. El programa crea productos y clientes, los guarda en un restaurante y luego muestra la información en consola.

## Estructura

```text
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
└── main.py
```

En la carpeta `modelos` están las clases `Producto` y `Cliente`. En la carpeta `servicios` está la clase `Restaurante`, que guarda las listas de productos y clientes. El archivo `main.py` es el que se ejecuta: crea los objetos, los agrega al restaurante y muestra la información.

## Ejecución

Entrar a la carpeta `restaurante_app` y ejecutar:

```bash
python main.py
```

## Reflexión

Lo que entendí de esta tarea es que tener el código separado en varios archivos ayuda a que el programa sea más ordenado. Cada archivo tiene su propia función: `modelos` guarda las clases de los productos y clientes, `servicios` tiene la clase que los administra y `main.py` crea los objetos y muestra los resultados. Así es más fácil entender el código y hacer cambios sin desordenar todo.