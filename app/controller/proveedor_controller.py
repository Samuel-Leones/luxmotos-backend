from fastapi import APIRouter, Depends

from app.dto.proveedor_dto import ProveedorEntrada, ProveedorSalida
from app.service.proveedor_service import ProveedorService
from app.util.dependencies import solo_admin, usuario_actual

router = APIRouter(prefix="/proveedores", tags=["Proveedores"], dependencies=[Depends(usuario_actual)])


@router.get("", response_model=list[ProveedorSalida])
def listar(servicio: ProveedorService = Depends()):
    return servicio.listar()


@router.get("/{id}", response_model=ProveedorSalida)
def obtener(id: int, servicio: ProveedorService = Depends()):
    return servicio.obtener(id)


@router.post("", status_code=201, response_model=ProveedorSalida)
def crear(datos: ProveedorEntrada, servicio: ProveedorService = Depends()):
    return servicio.crear(datos)


@router.put("/{id}", response_model=ProveedorSalida)
def actualizar(id: int, datos: ProveedorEntrada, servicio: ProveedorService = Depends()):
    return servicio.actualizar(id, datos)


@router.delete("/{id}", status_code=204, dependencies=[Depends(solo_admin)])
def eliminar(id: int, servicio: ProveedorService = Depends()):
    servicio.eliminar(id)
