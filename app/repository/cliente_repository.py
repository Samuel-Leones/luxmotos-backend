from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.model import Cliente


class ClienteRepository:
    def __init__(self, db: Session):
        self.db = db

    def listar(self) -> list[Cliente]:
        return list(self.db.scalars(select(Cliente).order_by(Cliente.nombre)))

    def obtener(self, id: int) -> Cliente | None:
        return self.db.get(Cliente, id)

    def obtener_por_documento(self, documento: str) -> Cliente | None:
        return self.db.scalar(select(Cliente).where(Cliente.documento == documento.strip()))

    def contar_total(self) -> int:
        return self.db.scalar(select(func.count(Cliente.id))) or 0

    def agregar(self, cliente: Cliente) -> Cliente:
        self.db.add(cliente)
        self.db.flush()
        return cliente

    def eliminar(self, cliente: Cliente) -> None:
        self.db.delete(cliente)
