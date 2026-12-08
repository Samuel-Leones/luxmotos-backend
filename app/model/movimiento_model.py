from datetime import datetime
from typing import Optional

from sqlalchemy import DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.config.database import Base


class Movimiento(Base):
    __tablename__ = "movimientos"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    producto_id: Mapped[int] = mapped_column(ForeignKey("productos.id"))
    usuario_id: Mapped[int | None] = mapped_column(ForeignKey("usuarios.id"), nullable=True)
    tipo: Mapped[str] = mapped_column(String(10))  # ENTRADA | SALIDA
    cantidad: Mapped[int] = mapped_column(Integer)
    stock_resultante: Mapped[int] = mapped_column(Integer)
    motivo: Mapped[str] = mapped_column(String(255), default="")
    fecha: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)

    producto: Mapped["Producto"] = relationship(back_populates="movimientos")
    usuario: Mapped[Optional["Usuario"]] = relationship()
