# Restaurante App

## Descripción

Aplicación académica de consola para practicar Programación Orientada a Objetos, colecciones, relaciones entre objetos y persistencia con archivos JSON.

El sistema administra cuatro colecciones relacionadas: **productos**, **usuarios**, **préstamos** y **ventas**.

Los productos tienen un **tipo**:

- **VENTA**: se vende y descuenta stock (ej. platos, bebidas, postres).
- **PRESTAMO**: se presta y se devuelve, sin descontar stock (ej. silla para bebé, cargador, juego de mesa, paraguas).

## Estructura

```
restaurante_app/
|
|-- datos/
|   |-- productos.json
|   |-- usuarios.json
|   |-- prestamos.json
|   `-- ventas.json
|
|-- modelos/
|   |-- __init__.py
|   |-- producto.py
|   |-- prestamo.py
|   |-- usuario.py
|   `-- venta.py
|
|-- servicios/
|   |-- __init__.py
|   |-- archivo_servicio.py
|   `-- restaurante.py
|
`-- main.py
```

- `modelos/`: clases principales del sistema y conversión a diccionario (`convertir_a_diccionario`).
- `servicios/`: `RestauranteServicio` contiene las reglas de negocio; `ArchivoServicio` carga y guarda los JSON.
- `datos/`: archivos JSON donde se conservan productos, usuarios, préstamos y ventas.
- `main.py`: menú de consola y entrada de datos del usuario.

## Operaciones principales

- Registrar, buscar, actualizar, eliminar y listar productos.
- Registrar, buscar, actualizar, eliminar y listar usuarios.
- **Prestar** un producto de tipo PRESTAMO (queda no disponible) y **devolverlo** (vuelve a estar disponible).
- **Vender** un producto de tipo VENTA (descuenta stock).
- Consultar los préstamos activos y las ventas de un usuario específico.
- Listar categorías únicas de productos usando `set`.
- Persistir toda la información en JSON.

## Reglas de negocio destacadas

- No se puede prestar un producto que no sea de tipo PRESTAMO, ni uno que ya esté prestado.
- No se puede vender un producto que no sea de tipo VENTA, ni sin stock suficiente.
- No se puede eliminar un producto que tenga un préstamo activo.
- No se puede eliminar un usuario que tenga préstamos activos.
- No se puede cambiar el tipo de un producto de PRESTAMO a VENTA si tiene un préstamo activo.

## Ejecución

Desde la carpeta `restaurante_app`, ejecutar:

```
python main.py
```

La aplicación carga automáticamente los archivos de `datos/` al iniciar y guarda los cambios después de cada operación importante.
