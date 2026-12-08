from fastapi import Depends
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.dto.auth_dto import LoginEntrada, LoginSalida, RegistroEntrada, UsuarioSalida
from app.exception.app_exceptions import ConflictoError, NoAutenticadoError
from app.model import Usuario
from app.repository.usuario_repository import UsuarioRepository
from app.util.security import crear_token, hashear, verificar


class AuthService:
    def __init__(self, db: Session = Depends(get_db)):
        self.db = db
        self.usuarios = UsuarioRepository(db)

    def registrar(self, datos: RegistroEntrada) -> UsuarioSalida:
        correo = datos.correo.strip().lower()
        if self.usuarios.obtener_por_correo(correo):
            raise ConflictoError("Ese correo ya está registrado.")
        usuario = Usuario(
            nombre=datos.nombre.strip(),
            correo=correo,
            contrasena_hash=hashear(datos.contrasena),
            rol="EMPLEADO",
        )
        self.usuarios.agregar(usuario)
        self.db.commit()
        return UsuarioSalida.desde_modelo(usuario)

    def iniciar_sesion(self, datos: LoginEntrada) -> LoginSalida:
        usuario = self.usuarios.obtener_por_correo(datos.correo.strip().lower())
        if usuario is None or not usuario.activo or not verificar(datos.contrasena, usuario.contrasena_hash):
            raise NoAutenticadoError("Correo o contraseña incorrectos.")
        return LoginSalida(access_token=crear_token(usuario.id), usuario=UsuarioSalida.desde_modelo(usuario))
