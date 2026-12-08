from pydantic import BaseModel, Field

from app.model import Producto


class ProductoCrear(BaseModel):
    codigo: str = Field(min_length=1, max_length=40)
    nombre: str = Field(min_length=1, max_length=120)
    descripcion: str = ""
    precio: float = Field(gt=0)
    stock: int = Field(default=0, ge=0)
    stock_minimo: int = Field(default=0, ge=0)
    categoria_id: int
    proveedor_id: int | None = None


class ProductoActualizar(BaseModel):
    codigo: str = Field(min_length=1, max_length=40)
    nombre: str = Field(min_length=1, max_length=120)
    descripcion: str = ""
    precio: float = Field(gt=0)
    stock_minimo: int = Field(default=0, ge=0)
    categoria_id: int
    proveedor_id: int | None = None


class ProductoSalida(BaseModel):
    id: int
    codigo: str
    nombre: str
    descripcion: str
    precio: float
    stock: int
    stock_minimo: int
    categoria_id: int
    categoria: str
    proveedor_id: int | None
    proveedor: str
    activo: bool

    @classmethod
    def desde_modelo(cls, p: Producto) -> "ProductoSalida":
        return cls(
            id=p.id,
            codigo=p.codigo,
            nombre=p.nombre,
            descripcion=p.descripcion or "",
            precio=float(p.precio),
            stock=p.stock,
            stock_minimo=p.stock_minimo,
            categoria_id=p.categoria_id,
            categoria=p.categoria.nombre if p.categoria else "",
            proveedor_id=p.proveedor_id,
            proveedor=p.proveedor.nombre if p.proveedor else "",
            activo=p.activo,
        )
