from contextlib import asynccontextmanager

from fastapi import FastAPI

from app import model
from app.config.database import Base, SessionLocal, engine
from app.config.settings import CARGAR_DATOS_DEMO
from app.controller import (
    auth_controller,
    categoria_controller,
    cliente_controller,
    inventario_controller,
    panel_controller,
    producto_controller,
    proveedor_controller,
)
from app.exception.handlers import registrar_manejadores
from app.util.seed import cargar_datos_demo


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    if CARGAR_DATOS_DEMO:
        with SessionLocal() as db:
            cargar_datos_demo(db)
    yield


app = FastAPI(
    title="LuxMotos Móvil - API",
    description="Backend de la app móvil LuxMotos (inventario, productos, clientes y movimientos).",
    version="1.0.0",
    lifespan=lifespan,
)

registrar_manejadores(app)

for modulo in (
    auth_controller,
    panel_controller,
    producto_controller,
    categoria_controller,
    proveedor_controller,
    cliente_controller,
    inventario_controller,
):
    app.include_router(modulo.router)


@app.get("/", tags=["Estado"])
def raiz():
    return {"servicio": "LuxMotos Móvil API", "estado": "activo", "documentacion": "/docs"}
