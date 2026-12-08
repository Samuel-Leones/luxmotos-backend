from fastapi import Depends
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.dto.cliente_dto import ClienteEntrada, ClienteSalida, CompraSalida
from app.exception.app_exceptions import ConflictoError, NoEncontradoError
from app.model import Cliente
from app.repository.cliente_repository import ClienteRepository
from app.repository.venta_repository import VentaRepository


class ClienteService:
    def __init__(self, db: Session = Depends(get_db)):
        self.db = db
        self.clientes = ClienteRepository(db)
        self.ventas = VentaRepository(db)

    def _obtener(self, id: int) -> Cliente:
        cliente = self.clientes.obtener(id)
        if cliente is None:
            raise NoEncontradoError("El cliente no existe.")
        return cliente

    def _validar_documento_libre(self, documento: str, excepto_id: int | None = None) -> None:
        existente = self.clientes.obtener_por_documento(documento)
        if existente and existente.id != excepto_id:
            raise ConflictoError("Ya existe un cliente con ese documento.")

    def listar(self) -> list[ClienteSalida]:
        return [ClienteSalida.desde_modelo(c) for c in self.clientes.listar()]

    def obtener(self, id: int) -> ClienteSalida:
        return ClienteSalida.desde_modelo(self._obtener(id))

    def compras(self, id: int) -> list[CompraSalida]:
        self._obtener(id)
        return [CompraSalida.desde_modelo(v) for v in self.ventas.listar_por_cliente(id)]

    def crear(self, datos: ClienteEntrada) -> ClienteSalida:
        self._validar_documento_libre(datos.documento)
        cliente = self.clientes.agregar(Cliente(**{k: v.strip() for k, v in datos.model_dump().items()}))
        self.db.commit()
        return ClienteSalida.desde_modelo(cliente)

    def actualizar(self, id: int, datos: ClienteEntrada) -> ClienteSalida:
        cliente = self._obtener(id)
        self._validar_documento_libre(datos.documento, excepto_id=id)
        for campo, valor in datos.model_dump().items():
            setattr(cliente, campo, valor.strip())
        self.db.commit()
        return ClienteSalida.desde_modelo(cliente)

    def eliminar(self, id: int) -> None:
        cliente = self._obtener(id)
        cantidad = self.ventas.contar_por_cliente(id)
        if cantidad:
            raise ConflictoError(f"No se puede eliminar: el cliente tiene {cantidad} compra(s) registrada(s).")
        self.clientes.eliminar(cliente)
        self.db.commit()
