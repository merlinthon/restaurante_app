from modelos.producto import Producto
from modelos.usuario import Usuario
from typing import List, Optional, Set

class Restaurante:
    def __init__(self):
        # Uso de LISTAS para colecciones dinámicas
        self.__productos: List[Producto] = []
        self.__usuarios: List[Usuario] = []

    # --- Gestión de Productos ---
    def registrar_producto(self, producto: Producto) -> bool:
        if self.buscar_producto_por_codigo(producto.codigo):
            return False  # Evita códigos duplicados
        self.__productos.append(producto)
        return True

    def buscar_producto_por_codigo(self, codigo: str) -> Optional[Producto]:
        for p in self.__productos:
            if p.codigo == codigo:
                return p
        return None

    def listar_productos(self) -> List[Producto]:
        return self.__productos

    def actualizar_producto(self, codigo: str, nuevo_nombre: str, nuevo_precio: float) -> bool:
        producto = self.buscar_producto_por_codigo(codigo)
        if producto:
            producto.nombre = nuevo_nombre
            producto.precio = nuevo_precio
            return True
        return False

    def eliminar_producto(self, codigo: str) -> bool:
        producto = self.buscar_producto_por_codigo(codigo)
        if producto:
            self.__productos.remove(producto)
            return True
        return False

    def obtener_categorias_unicas(self) -> Set[str]:
        # Uso de CONJUNTO (set) para obtener valores sin duplicados
        return {p.categoria for p in self.__productos}

    # --- Gestión de Usuarios ---
    def registrar_usuario(self, usuario: Usuario) -> bool:
        # Evitar identificaciones duplicadas
        for u in self.__usuarios:
            if u.identificacion == usuario.identificacion:
                return False
        self.__usuarios.append(usuario)
        return True

    def listar_usuarios(self) -> List[Usuario]:
        return self.__usuarios