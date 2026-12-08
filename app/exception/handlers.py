from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.exception.app_exceptions import AppError


def registrar_manejadores(app: FastAPI) -> None:

    @app.exception_handler(AppError)
    async def manejar_app_error(_: Request, error: AppError):
        return JSONResponse(status_code=error.codigo, content={"detail": error.mensaje})
