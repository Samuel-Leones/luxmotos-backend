from fastapi import Depends
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.dto.inventario_dto import MovimientoEntrada, MovimientoSalida
from app.exception.app_exceptions import NoEncontradoError, ReglaNegocioError
from app.model import Movimiento, Usuario
from app.repository.movimiento_repository import MovimientoRepository
from app.repository.producto_repository import ProductoRepository


class InventarioService:
    def __init__(self, db: Session = Depends(get_db)):
        self.db = db
        self.productos = ProductoRepository(db)
        self.movimientos = MovimientoRepository(db)

    def listar(self, producto_id: int | None = None) -> list[MovimientoSalida]:
        return [MovimientoSalida.desde_modelo(m) for m in self.movimientos.listar(producto_id)]

    def registrar(self, datos: MovimientoEntrada, usuario: Usuario) -> MovimientoSalida:
        producto = self.productos.obtener(datos.producto_id)
        if producto is None:
            raise NoEncontradoError("El producto no existe.")

        if datos.tipo == "SALIDA" and datos.cantidad > producto.stock:
            raise ReglaNegocioError(f"Stock insuficiente: solo quedan {producto.stock} unidades.")

        producto.stock += datos.cantidad if datos.tipo == "ENTRADA" else -datos.cantidad
        movimiento = self.movimientos.agregar(
            Movimiento(
                producto_id=producto.id,
                usuario_id=usuario.id,
                tipo=datos.tipo,
                cantidad=datos.cantidad,
                stock_resultante=producto.stock,
                motivo=datos.motivo.strip(),
            )
        )
        self.db.commit()
        self.db.refresh(movimiento)
        return MovimientoSalida.desde_modelo(movimiento)
