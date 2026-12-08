from pydantic import BaseModel


class PanelSalida(BaseModel):
    total_productos: int
    categorias_activas: int
    productos_stock_bajo: int
    productos_agotados: int
    ventas_mes: float
    total_vendido: float
    total_clientes: int
