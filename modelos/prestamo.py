class Prestamo:
    # Representa la relacion Usuario + Producto para articulos que se prestan
    # (no se venden). Mientras activo sea True, el producto esta prestado.
    def __init__(self, usuario_id: str, producto_codigo: str, activo: bool = True) -> None:
        self.usuario_id = usuario_id
        self.producto_codigo = producto_codigo
        self.activo = activo

    @property
    def usuario_id(self) -> str:
        return self._usuario_id

    @usuario_id.setter
    def usuario_id(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("La identificacion del usuario no puede estar vacia.")
        self._usuario_id = valor.strip()

    @property
    def producto_codigo(self) -> str:
        return self._producto_codigo

    @producto_codigo.setter
    def producto_codigo(self, valor: str) -> None:
        if not valor or not valor.strip():
            raise ValueError("El codigo del producto no puede estar vacio.")
        self._producto_codigo = valor.strip()

    @property
    def activo(self) -> bool:
        return self._activo

    @activo.setter
    def activo(self, valor: bool) -> None:
        self._activo = bool(valor)

    def finalizar(self) -> None:
        # Devolver un producto no borra el registro del prestamo; lo marca como finalizado.
        self.activo = False

    def convertir_a_diccionario(self) -> dict:
        return {
            "usuario_id": self.usuario_id,
            "producto_codigo": self.producto_codigo,
            "activo": self.activo,
        }

    def __str__(self) -> str:
        estado = "Activo" if self.activo else "Finalizado"
        return (
            f"Usuario: {self.usuario_id} | Producto: {self.producto_codigo} | "
            f"Estado: {estado}"
        )
