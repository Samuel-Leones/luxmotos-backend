from fastapi import Depends
from sqlalchemy.orm import Session

from app.config.database import get_db
from app.dto.categoria_dto import CategoriaEntrada, CategoriaSalida
from app.exception.app_exceptions import ConflictoError, NoEncontradoError
from app.model import Categoria
from app.repository.categoria_repository import CategoriaRepository


class CategoriaService:
    def __init__(self, db: Session = Depends(get_db)):
        self.db = db
        self.categorias = CategoriaRepository(db)

    def _obtener(self, id: int) -> Categoria:
        categoria = self.categorias.obtener(id)
        if categoria is None:
            raise NoEncontradoError("La categoría no existe.")
        return categoria

    def _validar_nombre_libre(self, nombre: str, excepto_id: int | None = None) -> None:
        existente = self.categorias.obtener_por_nombre(nombre)
        if existente and existente.id != excepto_id:
            raise ConflictoError("Ya existe una categoría con ese nombre.")

    def listar(self) -> list[CategoriaSalida]:
        return [CategoriaSalida.desde_modelo(c) for c in self.categorias.listar()]

    def obtener(self, id: int) -> CategoriaSalida:
        return CategoriaSalida.desde_modelo(self._obtener(id))

    def crear(self, datos: CategoriaEntrada) -> CategoriaSalida:
        self._validar_nombre_libre(datos.nombre)
        categoria = self.categorias.agregar(
            Categoria(nombre=datos.nombre.strip(), descripcion=datos.descripcion.strip())
        )
        self.db.commit()
        return CategoriaSalida.desde_modelo(categoria)

    def actualizar(self, id: int, datos: CategoriaEntrada) -> CategoriaSalida:
        categoria = self._obtener(id)
        self._validar_nombre_libre(datos.nombre, excepto_id=id)
        categoria.nombre = datos.nombre.strip()
        categoria.descripcion = datos.descripcion.strip()
        self.db.commit()
        return CategoriaSalida.desde_modelo(categoria)

    def eliminar(self, id: int) -> None:
        categoria = self._obtener(id)
        cantidad = self.categorias.contar_productos(id)
        if cantidad:
            raise ConflictoError(f"No se puede eliminar: la categoría tiene {cantidad} producto(s) asociado(s).")
        self.categorias.eliminar(categoria)
        self.db.commit()
