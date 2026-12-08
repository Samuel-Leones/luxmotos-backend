from fastapi import APIRouter, Depends

from app.dto.categoria_dto import CategoriaEntrada, CategoriaSalida
from app.service.categoria_service import CategoriaService
from app.util.dependencies import solo_admin, usuario_actual

router = APIRouter(prefix="/categorias", tags=["Categorías"], dependencies=[Depends(usuario_actual)])


@router.get("", response_model=list[CategoriaSalida])
def listar(servicio: CategoriaService = Depends()):
    return servicio.listar()


@router.get("/{id}", response_model=CategoriaSalida)
def obtener(id: int, servicio: CategoriaService = Depends()):
    return servicio.obtener(id)


@router.post("", status_code=201, response_model=CategoriaSalida)
def crear(datos: CategoriaEntrada, servicio: CategoriaService = Depends()):
    return servicio.crear(datos)


@router.put("/{id}", response_model=CategoriaSalida)
def actualizar(id: int, datos: CategoriaEntrada, servicio: CategoriaService = Depends()):
    return servicio.actualizar(id, datos)


@router.delete("/{id}", status_code=204, dependencies=[Depends(solo_admin)])
def eliminar(id: int, servicio: CategoriaService = Depends()):
    servicio.eliminar(id)
