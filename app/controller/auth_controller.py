from fastapi import APIRouter, Depends

from app.dto.auth_dto import LoginEntrada, LoginSalida, RegistroEntrada, UsuarioSalida
from app.model import Usuario
from app.service.auth_service import AuthService
from app.util.dependencies import usuario_actual

router = APIRouter(prefix="/autenticacion", tags=["Autenticación"])


@router.post("/registro", status_code=201, response_model=UsuarioSalida)
def registro(datos: RegistroEntrada, servicio: AuthService = Depends()):
    return servicio.registrar(datos)


@router.post("/login", response_model=LoginSalida)
def login(datos: LoginEntrada, servicio: AuthService = Depends()):
    return servicio.iniciar_sesion(datos)


@router.get("/yo", response_model=UsuarioSalida)
def yo(usuario: Usuario = Depends(usuario_actual)):
    return UsuarioSalida.desde_modelo(usuario)
