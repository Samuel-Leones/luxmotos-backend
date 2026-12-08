from fastapi import Depends
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.dto.producto_dto import ProductoActualizar, ProductoCrear, ProductoSalida
from app.exception.app_exceptions import ConflictoError, NoEncontradoError, ReglaNegocioError
from app.model import Producto
from app.repository.categoria_repository import CategoriaRepository
from app.repository.producto_repository import ProductoRepository
from app.repository.proveedor_repository import ProveedorRepository


class ProductoService:
    def __init__(self, db: Session = Depends(get_db)):
        self.db = db
        self.productos = ProductoRepository(db)
        self.categorias = CategoriaRepository(db)
        self.proveedores = ProveedorRepository(db)

    def _obtener(self, id: int) -> Producto:
        producto = self.productos.obtener(id)
        if producto is None:
            raise NoEncontradoError("El producto no existe.")
        return producto

    def _validar_codigo_libre(self, codigo: str, excepto_id: int | None = None) -> None:
        existente = self.productos.obtener_por_codigo(codigo)
        if existente and existente.id != excepto_id:
            raise ConflictoError("Ya existe un producto con ese código.")

    def _validar_relaciones(self, categoria_id: int, proveedor_id: int | None) -> None:
        if self.categorias.obtener(categoria_id) is None:
            raise ReglaNegocioError("La categoría seleccionada no existe.")
        if proveedor_id is not None and self.proveedores.obtener(proveedor_id) is None:
            raise ReglaNegocioError("El proveedor seleccionado no existe.")

    def listar(self) -> list[ProductoSalida]:
        return [ProductoSalida.desde_modelo(p) for p in self.productos.listar()]

    def obtener(self, id: int) -> ProductoSalida:
        return ProductoSalida.desde_modelo(self._obtener(id))

    def crear(self, datos: ProductoCrear) -> ProductoSalida:
        self._validar_codigo_libre(datos.codigo)
        self._validar_relaciones(datos.categoria_id, datos.proveedor_id)
        producto = self.productos.agregar(
            Producto(
                codigo=datos.codigo.strip(),
                nombre=datos.nombre.strip(),
                descripcion=datos.descripcion.strip(),
                precio=datos.precio,
                stock=datos.stock,
                stock_minimo=datos.stock_minimo,
                categoria_id=datos.categoria_id,
                proveedor_id=datos.proveedor_id,
            )
        )
        self.db.commit()
        self.db.refresh(producto)
        return ProductoSalida.desde_modelo(producto)

    def actualizar(self, id: int, datos: ProductoActualizar) -> ProductoSalida:
        producto = self._obtener(id)
        self._validar_codigo_libre(datos.codigo, excepto_id=id)
        self._validar_relaciones(datos.categoria_id, datos.proveedor_id)
        producto.codigo = datos.codigo.strip()
        producto.nombre = datos.nombre.strip()
        producto.descripcion = datos.descripcion.strip()
        producto.precio = datos.precio
        producto.stock_minimo = datos.stock_minimo
        producto.categoria_id = datos.categoria_id
        producto.proveedor_id = datos.proveedor_id
        self.db.commit()
        self.db.refresh(producto)
        return ProductoSalida.desde_modelo(producto)

    def eliminar(self, id: int) -> None:
        producto = self._obtener(id)
        self.productos.eliminar(producto)
        self.db.commit()
