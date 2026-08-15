import os
from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.restaurante import Restaurante

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

class MenuPrincipal:
    def __init__(self):
        self.servicio = Restaurante()
        # TUPLA: Información estable que no cambia durante la ejecución
        self.opciones_texto = (
            "Registrar producto",
            "Buscar producto",
            "Actualizar producto",
            "Eliminar producto",
            "Listar productos",
            "Registrar usuario",
            "Listar usuarios",
            "Mostrar categorías",
            "Salir"
        )

    def ejecutar(self):
        while True:
            # DICCIONARIO: Relación clave -> valor para las funciones del menú
            # Esto evita el uso excesivo de if-elif
            acciones = {
                "1": self.menu_registrar_producto,
                "2": self.menu_buscar_producto,
                "3": self.menu_actualizar_producto,
                "4": self.menu_eliminar_producto,
                "5": self.menu_listar_productos,
                "6": self.menu_registrar_usuario,
                "7": self.menu_listar_usuarios,
                "8": self.menu_mostrar_categorias,
                "9": exit
            }

            print("\n========================================")
            print("        SISTEMA DE RESTAURANTE")
            print("========================================")
            for i, opcion in enumerate(self.opciones_texto, 1):
                print(f"{i}. {opcion}")
                if i == 5 or i == 7: print("-" * 40)
            
            eleccion = input("\nSeleccione una opción: ")
            
            accion = acciones.get(eleccion)
            if accion:
                if eleccion == "9":
                    print("Saliendo del sistema...")
                    break
                accion()
            else:
                print("Opción no válida, intente de nuevo.")

    # --- Métodos de interacción (Input/Output) ---
    def menu_registrar_producto(self):
        try:
            codigo = input("Código: ")
            nombre = input("Nombre: ")
            cat = input("Categoría: ")
            precio = float(input("Precio: "))
            nuevo = Producto(codigo, nombre, cat, precio)
            if self.servicio.registrar_producto(nuevo):
                print("¡Producto registrado con éxito!")
            else:
                print("Error: El código ya existe.")
        except ValueError:
            print("Error: El precio debe ser un número.")

    def menu_buscar_producto(self):
        codigo = input("Ingrese el código a buscar: ")
        prod = self.servicio.buscar_producto_por_codigo(codigo)
        print(prod if prod else "Producto no encontrado.")

    def menu_actualizar_producto(self):
        try:
            codigo = input("Código del producto a editar: ")
            nombre = input("Nuevo nombre: ")
            precio = float(input("Nuevo precio: "))
            if self.servicio.actualizar_producto(codigo, nombre, precio):
                print("Producto actualizado.")
            else:
                print("No se encontró el producto.")
        except ValueError:
            print("Error: Entrada de datos inválida.")

    def menu_eliminar_producto(self):
        codigo = input("Código del producto a eliminar: ")
        if self.servicio.eliminar_producto(codigo):
            print("Producto eliminado.")
        else:
            print("No se encontró el producto.")

    def menu_listar_productos(self):
        productos = self.servicio.listar_productos()
        if not productos:
            print("No hay productos registrados.")
        for p in productos:
            print(p)

    def menu_registrar_usuario(self):
        cedula = input("Identificación: ")
        nombre = input("Nombre: ")
        correo = input("Correo: ")
        usuario = Usuario(cedula, nombre, correo)
        if self.servicio.registrar_usuario(usuario):
            print("Usuario registrado.")
        else:
            print("Error: La identificación ya existe.")

    def menu_listar_usuarios(self):
        usuarios = self.servicio.listar_usuarios()
        for u in usuarios:
            print(u)

    def menu_mostrar_categorias(self):
        categorias = self.servicio.obtener_categorias_unicas()
        if categorias:
            print(f"Categorías disponibles: {', '.join(categorias)}")
        else:
            print("No hay categorías (registre productos primero).")

if __name__ == "__main__":
    app = MenuPrincipal()
    app.ejecutar()