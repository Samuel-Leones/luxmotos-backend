from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.exception.app_exceptions import NoAutenticadoError, ProhibidoError
from app.model import Usuario
from app.repository.usuario_repository import UsuarioRepository
from app.util.security import leer_token

_bearer = HTTPBearer(auto_error=False)


def usuario_actual(
    credenciales: HTTPAuthorizationCredentials | None = Depends(_bearer),
    db: Session = Depends(get_db),
) -> Usuario:
    if credenciales is None:
        raise NoAutenticadoError("Debes iniciar sesión.")
    usuario_id = leer_token(credenciales.credentials)
    if usuario_id is None:
        raise NoAutenticadoError("Tu sesión venció. Inicia sesión de nuevo.")
    usuario = UsuarioRepository(db).obtener(usuario_id)
    if usuario is None or not usuario.activo:
        raise NoAutenticadoError("Usuario no válido.")
    return usuario


def solo_admin(usuario: Usuario = Depends(usuario_actual)) -> Usuario:
    if usuario.rol not in ("ADMINISTRADOR", "SUPER_USUARIO"):
        raise ProhibidoError("Solo un administrador puede eliminar.")
    return usuario
