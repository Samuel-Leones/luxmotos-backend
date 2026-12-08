from fastapi import APIRouter, Depends

from app.dto.cliente_dto import ClienteEntrada, ClienteSalida, CompraSalida
from app.service.cliente_service import ClienteService
from app.util.dependencies import solo_admin, usuario_actual

router = APIRouter(prefix="/clientes", tags=["Clientes"], dependencies=[Depends(usuario_actual)])


@router.get("", response_model=list[ClienteSalida])
def listar(servicio: ClienteService = Depends()):
    return servicio.listar()


@router.get("/{id}", response_model=ClienteSalida)
def obtener(id: int, servicio: ClienteService = Depends()):
    return servicio.obtener(id)


@router.get("/{id}/compras", response_model=list[CompraSalida])
def compras(id: int, servicio: ClienteService = Depends()):
    return servicio.compras(id)


@router.post("", status_code=201, response_model=ClienteSalida)
def crear(datos: ClienteEntrada, servicio: ClienteService = Depends()):
    return servicio.crear(datos)


@router.put("/{id}", response_model=ClienteSalida)
def actualizar(id: int, datos: ClienteEntrada, servicio: ClienteService = Depends()):
    return servicio.actualizar(id, datos)


@router.delete("/{id}", status_code=204, dependencies=[Depends(solo_admin)])
def eliminar(id: int, servicio: ClienteService = Depends()):
    servicio.eliminar(id)
