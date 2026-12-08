class AppError(Exception):

    codigo = 400

    def __init__(self, mensaje: str):
        super().__init__(mensaje)
        self.mensaje = mensaje


class ReglaNegocioError(AppError):
    codigo = 400


class NoAutenticadoError(AppError):
    codigo = 401


class ProhibidoError(AppError):
    codigo = 403


class NoEncontradoError(AppError):
    codigo = 404


class ConflictoError(AppError):
    codigo = 409
