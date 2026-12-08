from sqlalchemy import select
from sqlalchemy.orm import Session

from app.model import Movimiento


class MovimientoRepository:
    def __init__(self, db: Session):
        self.db = db

    def listar(self, producto_id: int | None = None) -> list[Movimiento]:
        consulta = select(Movimiento).order_by(Movimiento.fecha.desc(), Movimiento.id.desc())
        if producto_id is not None:
            consulta = consulta.where(Movimiento.producto_id == producto_id)
        return list(self.db.scalars(consulta))

    def agregar(self, movimiento: Movimiento) -> Movimiento:
        self.db.add(movimiento)
        self.db.flush()
        return movimiento
