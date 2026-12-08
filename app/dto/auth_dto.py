from pydantic import BaseModel, Field

from app.model import Usuario


class RegistroEntrada(BaseModel):
    nombre: str = Field(min_length=2, max_length=100)
    correo: str = Field(pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
    contrasena: str = Field(min_length=6, max_length=72)


class LoginEntrada(BaseModel):
    correo: str
    contrasena: str


class UsuarioSalida(BaseModel):
    id: int
    nombre: str
    correo: str
    rol: str

    @classmethod
    def desde_modelo(cls, u: Usuario) -> "UsuarioSalida":
        return cls(id=u.id, nombre=u.nombre, correo=u.correo, rol=u.rol)


class LoginSalida(BaseModel):
    access_token: str
    token_type: str = "bearer"
    usuario: UsuarioSalida
