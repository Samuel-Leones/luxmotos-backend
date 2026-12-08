# Importar todos los modelos aquí hace que SQLAlchemy conozca las relaciones entre tablas.
from app.model.categoria_model import Categoria
from app.model.cliente_model import Cliente
from app.model.movimiento_model import Movimiento
from app.model.producto_model import Producto
from app.model.proveedor_model import Proveedor
from app.model.usuario_model import Usuario
from app.model.venta_model import Venta

__all__ = ["Categoria", "Cliente", "Movimiento", "Producto", "Proveedor", "Usuario", "Venta"]
