from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.model import Categoria, Producto


class CategoriaRepository:
    def __init__(self, db: Session):
        self.db = db

    def listar(self) -> list[Categoria]:
        return list(self.db.scalars(select(Categoria).order_by(Categoria.nombre)))

    def obtener(self, id: int) -> Categoria | None:
        return self.db.get(Categoria, id)

    def obtener_por_nombre(self, nombre: str) -> Categoria | None:
        return self.db.scalar(select(Categoria).where(func.lower(Categoria.nombre) == nombre.strip().lower()))

    def contar_productos(self, id: int) -> int:
        return self.db.scalar(select(func.count(Producto.id)).where(Producto.categoria_id == id)) or 0

    def contar_activas(self) -> int:
        return self.db.scalar(select(func.count(Categoria.id)).where(Categoria.activo.is_(True))) or 0

    def agregar(self, categoria: Categoria) -> Categoria:
        self.db.add(categoria)
        self.db.flush()
        return categoria

    def eliminar(self, categoria: Categoria) -> None:
        self.db.delete(categoria)
