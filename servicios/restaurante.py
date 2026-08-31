from modelos.producto import Producto
from modelos.prestamo import Prestamo
from modelos.usuario import Usuario
from modelos.venta import Venta


class RestauranteServicio:
    def __init__(
        self,
        productos_iniciales: list[Producto] | None = None,
        usuarios_iniciales: list[Usuario] | None = None,
        prestamos_iniciales: list[Prestamo] | None = None,
        ventas_iniciales: list[Venta] | None = None,
    ) -> None:
        # El servicio administra cuatro colecciones relacionadas entre si.
        self._productos: list[Producto] = (
            productos_iniciales.copy() if productos_iniciales else []
        )
        self._usuarios: list[Usuario] = (
            usuarios_iniciales.copy() if usuarios_iniciales else []
        )
        self._prestamos: list[Prestamo] = (
            prestamos_iniciales.copy() if prestamos_iniciales else []
        )
        self._ventas: list[Venta] = ventas_iniciales.copy() if ventas_iniciales else []
        self.sincronizar_estado_prestamos()

    def sincronizar_estado_prestamos(self) -> None:
        # Al cargar desde JSON, primero todos los productos de prestamo quedan libres.
        for producto in self._productos:
            if producto.es_de_prestamo():
                producto.disponible = True

        # Luego cada prestamo activo vuelve a marcar su producto como no disponible.
        for prestamo in self._prestamos:
            if prestamo.activo:
                producto = self.buscar_producto(prestamo.producto_codigo)
                if producto is not None and producto.es_de_prestamo():
                    producto.disponible = False

    # ------------------------------------------------------------------
    # Productos
    # ------------------------------------------------------------------
    def registrar_producto(self, producto: Producto) -> bool:
        if self.buscar_producto(producto.codigo) is not None:
            return False

        self._productos.append(producto)
        return True

    def buscar_producto(self, codigo: str) -> Producto | None:
        codigo = codigo.strip()
        for producto in self._productos:
            if producto.codigo == codigo:
                return producto
        return None

    def actualizar_producto(
        self,
        codigo: str,
        nuevo_nombre: str,
        nueva_categoria: str,
        nuevo_precio: float,
        nuevo_tipo: str,
        nuevo_stock: int,
    ) -> bool:
        producto = self.buscar_producto(codigo)
        if producto is None:
            return False

        # No cambiamos a VENTA un producto que todavia tiene un prestamo activo.
        tipo_normalizado = nuevo_tipo.strip().upper()
        if (
            self.buscar_prestamo_activo(codigo) is not None
            and tipo_normalizado != Producto.TIPO_PRESTAMO
        ):
            return False

        producto.nombre = nuevo_nombre
        producto.categoria = nueva_categoria
        producto.precio = nuevo_precio
        producto.tipo = nuevo_tipo
        producto.stock = nuevo_stock
        if producto.es_de_venta():
            producto.disponible = False
        return True

    def eliminar_producto(self, codigo: str) -> bool:
        producto = self.buscar_producto(codigo)
        if producto is None:
            return False
        if self.buscar_prestamo_activo(codigo) is not None:
            return False

        self._productos.remove(producto)
        return True

    def listar_productos(self) -> list[Producto]:
        return self._productos.copy()

    def contar_productos(self) -> int:
        return len(self._productos)

    # ------------------------------------------------------------------
    # Usuarios
    # ------------------------------------------------------------------
    def registrar_usuario(self, usuario: Usuario) -> bool:
        if self.buscar_usuario(usuario.identificacion) is not None:
            return False

        self._usuarios.append(usuario)
        return True

    def buscar_usuario(self, identificacion: str) -> Usuario | None:
        identificacion = identificacion.strip()
        for usuario in self._usuarios:
            if usuario.identificacion == identificacion:
                return usuario
        return None

    def actualizar_usuario(self, identificacion: str, nuevo_nombre: str) -> bool:
        usuario = self.buscar_usuario(identificacion)
        if usuario is None:
            return False

        usuario.nombre = nuevo_nombre
        return True

    def eliminar_usuario(self, identificacion: str) -> bool:
        usuario = self.buscar_usuario(identificacion)
        if usuario is None:
            return False
        if self.usuario_tiene_prestamos_activos(identificacion):
            return False

        self._usuarios.remove(usuario)
        return True

    def listar_usuarios(self) -> list[Usuario]:
        return self._usuarios.copy()

    # ------------------------------------------------------------------
    # Prestamos y ventas
    # ------------------------------------------------------------------
    def prestar_producto(self, codigo_producto: str, identificacion_usuario: str) -> bool:
        # Operacion central: Usuario -> Prestamo -> Producto.
        usuario = self.buscar_usuario(identificacion_usuario)
        producto = self.buscar_producto(codigo_producto)

        if usuario is None or producto is None:
            return False
        if not producto.es_de_prestamo():
            return False
        if not producto.disponible:
            return False
        if self.buscar_prestamo_activo(producto.codigo) is not None:
            return False

        prestamo = Prestamo(usuario.identificacion, producto.codigo)
        self._prestamos.append(prestamo)
        producto.prestar()
        return True

    def devolver_producto(self, codigo_producto: str, identificacion_usuario: str) -> bool:
        prestamo = self.buscar_prestamo_activo(codigo_producto)
        producto = self.buscar_producto(codigo_producto)

        if prestamo is None or producto is None:
            return False
        if prestamo.usuario_id != identificacion_usuario.strip():
            return False
        if producto.disponible:
            return False

        prestamo.finalizar()
        producto.devolver()
        return True

    def vender_producto(
        self,
        codigo_producto: str,
        identificacion_usuario: str,
        cantidad: int = 1,
    ) -> bool:
        # Operacion de venta: Usuario -> Venta -> Producto.
        usuario = self.buscar_usuario(identificacion_usuario)
        producto = self.buscar_producto(codigo_producto)

        if usuario is None or producto is None:
            return False
        if not producto.es_de_venta():
            return False
        if producto.stock < cantidad:
            return False

        venta = Venta(usuario.identificacion, producto.codigo, cantidad)
        self._ventas.append(venta)
        producto.vender(cantidad)
        return True

    def buscar_prestamo_activo(self, codigo_producto: str) -> Prestamo | None:
        codigo_producto = codigo_producto.strip()
        for prestamo in self._prestamos:
            if prestamo.producto_codigo == codigo_producto and prestamo.activo:
                return prestamo
        return None

    def usuario_tiene_prestamos_activos(self, identificacion: str) -> bool:
        identificacion = identificacion.strip()
        for prestamo in self._prestamos:
            if prestamo.usuario_id == identificacion and prestamo.activo:
                return True
        return False

    def obtener_identificacion_prestamo(self, codigo_producto: str) -> str | None:
        prestamo = self.buscar_prestamo_activo(codigo_producto)
        if prestamo is None:
            return None
        return prestamo.usuario_id

    def listar_prestamos(self) -> list[Prestamo]:
        return self._prestamos.copy()

    def listar_ventas(self) -> list[Venta]:
        return self._ventas.copy()

    def consultar_operaciones_usuario(
        self,
        identificacion_usuario: str,
    ) -> tuple[list[Prestamo], list[Venta]]:
        # Consulta pedagogica: filtrar dos colecciones usando el id del usuario.
        identificacion_usuario = identificacion_usuario.strip()
        prestamos_usuario: list[Prestamo] = []
        ventas_usuario: list[Venta] = []

        for prestamo in self._prestamos:
            if prestamo.usuario_id == identificacion_usuario and prestamo.activo:
                prestamos_usuario.append(prestamo)

        for venta in self._ventas:
            if venta.usuario_id == identificacion_usuario:
                ventas_usuario.append(venta)

        return prestamos_usuario, ventas_usuario

    def obtener_categorias_unicas(self) -> set[str]:
        categorias: set[str] = set()
        for producto in self._productos:
            categorias.add(producto.categoria)
        return categorias

    def existe_categoria(self, categoria: str) -> bool:
        return categoria.strip() in self.obtener_categorias_unicas()
