import os

from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./luxmotos.db")
SECRET_KEY = os.getenv("SECRET_KEY", "clave-solo-para-desarrollo")
TOKEN_MINUTOS = int(os.getenv("TOKEN_MINUTOS", "120"))
CARGAR_DATOS_DEMO = os.getenv("CARGAR_DATOS_DEMO", "true").lower() == "true"
