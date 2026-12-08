from fastapi import APIRouter, Depends

from app.dto.panel_dto import PanelSalida
from app.service.panel_service import PanelService
from app.util.dependencies import usuario_actual

router = APIRouter(prefix="/panel", tags=["Panel"], dependencies=[Depends(usuario_actual)])


@router.get("/estadisticas", response_model=PanelSalida)
def estadisticas(servicio: PanelService = Depends()):
    return servicio.estadisticas()
