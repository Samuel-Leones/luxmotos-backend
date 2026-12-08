from datetime import datetime

from fastapi import Depends
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.dto.panel_dto import PanelSalida
from app.repository.categoria_repository import CategoriaRepository
from app.repository.cliente_repository import ClienteRepository
from app.repository.producto_repository import ProductoRepository
from app.repository.venta_repository import VentaRepository


class PanelService:
    def __init__(self, db: Session = Depends(get_db)):
        self.productos = ProductoRepository(db)
        self.categorias = CategoriaRepository(db)
        self.clientes = ClienteRepository(db)
        self.ventas = VentaRepository(db)

    def estadisticas(self) -> PanelSalida:
        inicio_mes = datetime.now().replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        return PanelSalida(
            total_productos=self.productos.contar_total(),
            categorias_activas=self.categorias.contar_activas(),
            productos_stock_bajo=self.productos.contar_stock_bajo(),
            productos_agotados=self.productos.contar_agotados(),
            ventas_mes=self.ventas.sumar_total(desde=inicio_mes),
            total_vendido=self.ventas.sumar_total(),
            total_clientes=self.clientes.contar_total(),
        )
