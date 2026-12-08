from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.model import Producto, Proveedor


class ProveedorRepository:
    def __init__(self, db: Session):
        self.db = db

    def listar(self) -> list[Proveedor]:
        return list(self.db.scalars(select(Proveedor).order_by(Proveedor.nombre)))

    def obtener(self, id: int) -> Proveedor | None:
        return self.db.get(Proveedor, id)

    def contar_productos(self, id: int) -> int:
        return self.db.scalar(select(func.count(Producto.id)).where(Producto.proveedor_id == id)) or 0

    def agregar(self, proveedor: Proveedor) -> Proveedor:
        self.db.add(proveedor)
        self.db.flush()
        return proveedor

    def eliminar(self, proveedor: Proveedor) -> None:
        self.db.delete(proveedor)
