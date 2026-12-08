from fastapi import Depends
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.dto.proveedor_dto import ProveedorEntrada, ProveedorSalida
from app.exception.app_exceptions import ConflictoError, NoEncontradoError
from app.model import Proveedor
from app.repository.proveedor_repository import ProveedorRepository


class ProveedorService:
    def __init__(self, db: Session = Depends(get_db)):
        self.db = db
        self.proveedores = ProveedorRepository(db)

    def _obtener(self, id: int) -> Proveedor:
        proveedor = self.proveedores.obtener(id)
        if proveedor is None:
            raise NoEncontradoError("El proveedor no existe.")
        return proveedor

    def listar(self) -> list[ProveedorSalida]:
        return [ProveedorSalida.desde_modelo(p) for p in self.proveedores.listar()]

    def obtener(self, id: int) -> ProveedorSalida:
        return ProveedorSalida.desde_modelo(self._obtener(id))

    def crear(self, datos: ProveedorEntrada) -> ProveedorSalida:
        proveedor = self.proveedores.agregar(Proveedor(**{k: v.strip() for k, v in datos.model_dump().items()}))
        self.db.commit()
        return ProveedorSalida.desde_modelo(proveedor)

    def actualizar(self, id: int, datos: ProveedorEntrada) -> ProveedorSalida:
        proveedor = self._obtener(id)
        for campo, valor in datos.model_dump().items():
            setattr(proveedor, campo, valor.strip())
        self.db.commit()
        return ProveedorSalida.desde_modelo(proveedor)

    def eliminar(self, id: int) -> None:
        proveedor = self._obtener(id)
        cantidad = self.proveedores.contar_productos(id)
        if cantidad:
            raise ConflictoError(f"No se puede eliminar: el proveedor surte {cantidad} producto(s).")
        self.proveedores.eliminar(proveedor)
        self.db.commit()
