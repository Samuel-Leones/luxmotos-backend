from pydantic import BaseModel, Field

from app.model import Proveedor


class ProveedorEntrada(BaseModel):
    nombre: str = Field(min_length=1, max_length=120)
    contacto: str = ""
    telefono: str = ""
    correo: str = ""


class ProveedorSalida(BaseModel):
    id: int
    nombre: str
    contacto: str
    telefono: str
    correo: str

    @classmethod
    def desde_modelo(cls, p: Proveedor) -> "ProveedorSalida":
        return cls(
            id=p.id,
            nombre=p.nombre,
            contacto=p.contacto or "",
            telefono=p.telefono or "",
            correo=p.correo or "",
        )
