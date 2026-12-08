from datetime import datetime

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.model import Venta


class VentaRepository:
    def __init__(self, db: Session):
        self.db = db

    def listar_por_cliente(self, cliente_id: int) -> list[Venta]:
        consulta = select(Venta).where(Venta.cliente_id == cliente_id).order_by(Venta.fecha.desc())
        return list(self.db.scalars(consulta))

    def contar_por_cliente(self, cliente_id: int) -> int:
        return self.db.scalar(select(func.count(Venta.id)).where(Venta.cliente_id == cliente_id)) or 0

    def sumar_total(self, desde: datetime | None = None) -> float:
        """Suma de ventas no anuladas, opcionalmente desde una fecha."""
        consulta = select(func.coalesce(func.sum(Venta.total), 0)).where(Venta.estado != "ANULADA")
        if desde is not None:
            consulta = consulta.where(Venta.fecha >= desde)
        return float(self.db.scalar(consulta))
