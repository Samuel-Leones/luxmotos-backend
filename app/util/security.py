from datetime import datetime, timedelta, timezone

import bcrypt
import jwt

from app.config.settings import SECRET_KEY, TOKEN_MINUTOS

ALGORITMO = "HS256"


def hashear(contrasena: str) -> str:
    return bcrypt.hashpw(contrasena.encode()[:72], bcrypt.gensalt()).decode()


def verificar(contrasena: str, hash_guardado: str) -> bool:
    try:
        return bcrypt.checkpw(contrasena.encode()[:72], hash_guardado.encode())
    except ValueError:
        return False


def crear_token(usuario_id: int) -> str:
    vence = datetime.now(timezone.utc) + timedelta(minutes=TOKEN_MINUTOS)
    return jwt.encode({"sub": str(usuario_id), "exp": vence}, SECRET_KEY, algorithm=ALGORITMO)


def leer_token(token: str) -> int | None:
    try:
        datos = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITMO])
        return int(datos["sub"])
    except (jwt.PyJWTError, KeyError, ValueError):
        return None
