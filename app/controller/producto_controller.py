from fastapi import APIRouter, Depends

from app.dto.producto_dto import ProductoActualizar, ProductoCrear, ProductoSalida
from app.service.producto_service import ProductoService
from app.util.dependencies import solo_admin, usuario_actual

router = APIRouter(prefix="/productos", tags=["Productos"], dependencies=[Depends(usuario_actual)])


@router.get("", response_model=list[ProductoSalida])
def listar(servicio: ProductoService = Depends()):
    return servicio.listar()


@router.get("/{id}", response_model=ProductoSalida)
def obtener(id: int, servicio: ProductoService = Depends()):
    return servicio.obtener(id)


@router.post("", status_code=201, response_model=ProductoSalida)
def crear(datos: ProductoCrear, servicio: ProductoService = Depends()):
    return servicio.crear(datos)


@router.put("/{id}", response_model=ProductoSalida)
def actualizar(id: int, datos: ProductoActualizar, servicio: ProductoService = Depends()):
    return servicio.actualizar(id, datos)


@router.delete("/{id}", status_code=204, dependencies=[Depends(solo_admin)])
def eliminar(id: int, servicio: ProductoService = Depends()):
    servicio.eliminar(id)
