from sqlalchemy import select
from sqlalchemy.orm import Session

from app.model import Usuario


class UsuarioRepository:
    def __init__(self, db: Session):
        self.db = db

    def obtener(self, id: int) -> Usuario | None:
        return self.db.get(Usuario, id)

    def obtener_por_correo(self, correo: str) -> Usuario | None:
        return self.db.scalar(select(Usuario).where(Usuario.correo == correo))

    def agregar(self, usuario: Usuario) -> Usuario:
        self.db.add(usuario)
        self.db.flush()
        return usuario
