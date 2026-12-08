from datetime import datetime

from pydantic import BaseModel, Field

from app.model import Cliente, Venta


class ClienteEntrada(BaseModel):
    nombre: str = Field(min_length=1, max_length=120)
    documento: str = Field(min_length=1, max_length=30)
    telefono: str = ""
    correo: str = ""
    direccion: str = ""


class ClienteSalida(BaseModel):
    id: int
    nombre: str
    documento: str
    telefono: str
    correo: str
    direccion: str

    @classmethod
    def desde_modelo(cls, c: Cliente) -> "ClienteSalida":
        return cls(
            id=c.id,
            nombre=c.nombre,
            documento=c.documento,
            telefono=c.telefono or "",
            correo=c.correo or "",
            direccion=c.direccion or "",
        )


class CompraSalida(BaseModel):
    id: int
    fecha: datetime
    total: float
    estado: str

    @classmethod
    def desde_modelo(cls, v: Venta) -> "CompraSalida":
        return cls(id=v.id, fecha=v.fecha, total=float(v.total), estado=v.estado)
