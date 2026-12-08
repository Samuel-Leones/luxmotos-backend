from datetime import datetime

from pydantic import BaseModel, Field

from app.model import Movimiento


class MovimientoEntrada(BaseModel):
    producto_id: int
    tipo: str = Field(pattern="^(ENTRADA|SALIDA)$")
    cantidad: int = Field(gt=0)
    motivo: str = Field(min_length=1, max_length=255)


class MovimientoSalida(BaseModel):
    id: int
    producto_id: int
    fecha: datetime
    tipo: str
    cantidad: int
    stock_resultante: int
    motivo: str
    usuario: str

    @classmethod
    def desde_modelo(cls, m: Movimiento) -> "MovimientoSalida":
        return cls(
            id=m.id,
            producto_id=m.producto_id,
            fecha=m.fecha,
            tipo=m.tipo,
            cantidad=m.cantidad,
            stock_resultante=m.stock_resultante,
            motivo=m.motivo or "",
            usuario=m.usuario.nombre if m.usuario else "",
        )
