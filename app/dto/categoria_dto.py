from pydantic import BaseModel, Field

from app.model import Categoria


class CategoriaEntrada(BaseModel):
    nombre: str = Field(min_length=1, max_length=80)
    descripcion: str = ""


class CategoriaSalida(BaseModel):
    id: int
    nombre: str
    descripcion: str
    activo: bool

    @classmethod
    def desde_modelo(cls, c: Categoria) -> "CategoriaSalida":
        return cls(id=c.id, nombre=c.nombre, descripcion=c.descripcion or "", activo=c.activo)
