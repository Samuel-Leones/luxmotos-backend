from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.model import Producto


class ProductoRepository:
    def __init__(self, db: Session):
        self.db = db

    def listar(self) -> list[Producto]:
        return list(self.db.scalars(select(Producto).order_by(Producto.nombre)))

    def obtener(self, id: int) -> Producto | None:
        return self.db.get(Producto, id)

    def obtener_por_codigo(self, codigo: str) -> Producto | None:
        return self.db.scalar(select(Producto).where(func.lower(Producto.codigo) == codigo.strip().lower()))

    def contar_total(self) -> int:
        return self.db.scalar(select(func.count(Producto.id))) or 0

    def contar_stock_bajo(self) -> int:
        consulta = select(func.count(Producto.id)).where(Producto.stock > 0, Producto.stock <= Producto.stock_minimo)
        return self.db.scalar(consulta) or 0

    def contar_agotados(self) -> int:
        return self.db.scalar(select(func.count(Producto.id)).where(Producto.stock <= 0)) or 0

    def agregar(self, producto: Producto) -> Producto:
        self.db.add(producto)
        self.db.flush()
        return producto

    def eliminar(self, producto: Producto) -> None:
        self.db.delete(producto)  
