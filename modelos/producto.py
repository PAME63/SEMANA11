class Producto:
    # Un producto de tipo PRESTAMO se presta y se devuelve (ej: silla para bebe,
    # cargador, juego de mesa). Un producto de tipo VENTA se vende y baja stock
    # (ej: platos, bebidas). El tipo define que operaciones puede recibir.
    TIPO_PRESTAMO = "PRESTAMO"
    TIPO_VENTA = "VENTA"
    TIPOS_VALIDOS = (TIPO_PRESTAMO, TIPO_VENTA)

    def __init__(
        self,
        codigo: str,
        nombre: str,
        categoria: str,
        precio: float,
        tipo: str = TIPO_VENTA,
        disponible: bool = True,
        stock: int = 0,
    ) -> None:
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.tipo = tipo
        self.disponible = disponible
        self.stock = stock
        # Un producto de venta no se presta, por eso no usa disponibilidad.
        if self.es_de_venta():
            self.disponible = False

    @property
    def codigo(self) -> str:
        return self._codigo

    @codigo.setter
    def codigo(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El codigo no puede estar vacio.")
        self._codigo = valor.strip()

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El campo nombre no puede estar vacio.")
        self._nombre = valor.strip()

    @property
    def categoria(self) -> str:
        return self._categoria

    @categoria.setter
    def categoria(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("La categoria no puede estar vacia.")
        self._categoria = valor.strip()

    @property
    def precio(self) -> float:
        return self._precio

    @precio.setter
    def precio(self, valor: float) -> None:
        try:
            precio = float(valor)
        except (TypeError, ValueError):
            raise ValueError("El precio debe ser un numero.")

        if precio < 0:
            raise ValueError("El precio no puede ser negativo.")

        self._precio = precio

    @property
    def tipo(self) -> str:
        return self._tipo

    @tipo.setter
    def tipo(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El tipo no puede estar vacio.")

        tipo_normalizado = valor.strip().upper()
        if tipo_normalizado not in self.TIPOS_VALIDOS:
            raise ValueError("El tipo debe ser PRESTAMO o VENTA.")

        self._tipo = tipo_normalizado

    @property
    def disponible(self) -> bool:
        return self._disponible

    @disponible.setter
    def disponible(self, valor: bool) -> None:
        self._disponible = bool(valor)

    @property
    def stock(self) -> int:
        return self._stock

    @stock.setter
    def stock(self, valor: int) -> None:
        try:
            stock = int(valor)
        except (TypeError, ValueError):
            raise ValueError("El stock debe ser un numero entero.")

        if stock < 0:
            raise ValueError("El stock no puede ser negativo.")

        self._stock = stock

    @property
    def estado(self) -> str:
        # El estado se muestra segun el tipo de producto.
        if self.es_de_venta():
            return f"Stock: {self.stock}"
        if self._disponible:
            return "Disponible"
        return "Prestado"

    def es_de_prestamo(self) -> bool:
        return self.tipo == self.TIPO_PRESTAMO

    def es_de_venta(self) -> bool:
        return self.tipo == self.TIPO_VENTA

    def prestar(self) -> bool:
        # Operacion de PRESTAMO: cambia disponible de True a False.
        if not self.es_de_prestamo() or not self._disponible:
            return False
        self._disponible = False
        return True

    def devolver(self) -> bool:
        # Operacion de DEVOLUCION: termina el prestamo y vuelve disponible.
        if not self.es_de_prestamo() or self._disponible:
            return False
        self._disponible = True
        return True

    def vender(self, cantidad: int = 1) -> bool:
        # Operacion de VENTA: no cambia disponibilidad, disminuye stock.
        if not self.es_de_venta():
            return False
        if cantidad <= 0 or self.stock < cantidad:
            return False

        self.stock -= cantidad
        return True

    def convertir_a_diccionario(self) -> dict:
        return {
            "codigo": self.codigo,
            "nombre": self.nombre,
            "categoria": self.categoria,
            "precio": self.precio,
            "tipo": self.tipo,
            "disponible": self.disponible,
            "stock": self.stock,
        }

    def __str__(self) -> str:
        return (
            f"Codigo: {self.codigo} | Nombre: {self.nombre} | "
            f"Categoria: {self.categoria} | Precio: ${self.precio:.2f} | "
            f"Tipo: {self.tipo} | Estado: {self.estado}"
        )
