from fastapi import APIRouter, Depends

from app.dto.inventario_dto import MovimientoEntrada, MovimientoSalida
from app.model import Usuario
from app.service.inventario_service import InventarioService
from app.util.dependencies import usuario_actual

router = APIRouter(prefix="/inventario", tags=["Inventario"], dependencies=[Depends(usuario_actual)])


@router.get("/movimientos", response_model=list[MovimientoSalida])
def listar(producto_id: int | None = None, servicio: InventarioService = Depends()):
    return servicio.listar(producto_id)


@router.post("/movimientos", status_code=201, response_model=MovimientoSalida)
def registrar(
    datos: MovimientoEntrada,
    servicio: InventarioService = Depends(),
    usuario: Usuario = Depends(usuario_actual),
):
    return servicio.registrar(datos, usuario)
