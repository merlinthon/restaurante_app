# Restaurante App - Semana 9 (POO)

**Estudiante:** Merlinthon Wilfrido España Carbo

**Asignatura:** Programación Orientada a Objetos  

## Descripción
Este sistema permite la administración básica de productos y usuarios para un restaurante, aplicando principios de modularidad y estructuras de datos en Python.

## Estructura del Proyecto
- `modelos/`: Contiene las clases `Producto` y `Usuario`.
- `servicios/`: Contiene la clase `Restaurante`, que gestiona la lógica de negocio y las colecciones.
- `main.py`: Punto de entrada que gestiona la interfaz de consola.

## Aplicación de Estructuras de Datos
1.  **List (list):** Se utiliza en el servicio para almacenar las colecciones de objetos `Producto` y `Usuario`, permitiendo agregar, eliminar y recorrer los datos dinámicamente.
2.  **Tuple (tuple):** Se utiliza en `main.py` para almacenar las etiquetas del menú, ya que son datos constantes que no deben modificarse durante la ejecución.
3.  **Dictionary (dict):** Se utiliza para mapear las opciones del menú con sus funciones respectivas, optimizando la legibilidad y evitando múltiples condicionales `if`.
4.  **Set (set):** Se utiliza para extraer y mostrar las categorías de los productos sin repeticiones, aprovechando la propiedad de unicidad de los conjuntos.

## Instrucciones de Ejecución
1. Navegue hasta la carpeta raíz del proyecto.
2. Ejecute el comando: `python main.py`

## Reflexión
La selección de una estructura de datos adecuada permite que el código sea más eficiente y legible. Por ejemplo, al usar un `set` logré simplifica drásticamente la tarea de filtrar elementos únicos, mientras que un `dict` me facilitó el mantenimiento del flujo del programa.