# LuxMotos Móvil – Backend (FastAPI + PostgreSQL en Neon)

API REST del proyecto final de Android **LuxMotos Móvil** (inventario, productos, categorías, proveedores, clientes y movimientos de stock). La consume la app Kotlin/Compose del repositorio de la aplicación.

- **Lenguaje / framework:** Python 3.11+ con FastAPI
- **Base de datos:** PostgreSQL alojado en [Neon](https://neon.tech) (también funciona con MySQL 8 o SQLite)
- **Acceso a datos:** SQLAlchemy 2
- **Seguridad:** token JWT (dura 30 minutos) y contraseñas con bcrypt

## Requisitos

- Python 3.11 o superior
- Una cuenta gratuita en Neon con un proyecto y su cadena de conexión (`DATABASE_URL`)
- Opcional: MySQL 8 o SQLite si no quieres usar Neon

## Cómo ejecutarlo

1. Crear y activar el entorno virtual:

   ```bash
   python -m venv venv
   venv\Scripts\activate          # Windows
   source venv/bin/activate       # Linux / macOS
   ```

2. Instalar las dependencias:

   ```bash
   pip install -r requirements.txt
   ```

3. Copiar la plantilla de configuración:

   ```bash
   copy .env.example .env         # Windows
   cp .env.example .env           # Linux / macOS
   ```

4. Editar `.env` y pegar la cadena de conexión de Neon (en el panel de Neon: **Connect**). Debe empezar por `postgresql+psycopg2://` y terminar con `?sslmode=require`:

   ```env
   DATABASE_URL=postgresql+psycopg2://USUARIO:CLAVE@HOST.neon.tech/NOMBRE_BD?sslmode=require
   SECRET_KEY=una-cadena-larga-y-aleatoria
   TOKEN_MINUTOS=30
   CARGAR_DATOS_DEMO=true
   ```

   > El archivo `.env` contiene credenciales: **no se sube al repositorio** (ya está en `.gitignore`). Solo se sube `.env.example`, que no lleva claves reales.

5. (Opcional) Crear las tablas a mano: abrir el **SQL Editor** de Neon, pegar el contenido de `database/schema.sql` y pulsar **Run**. Si se omite este paso no pasa nada: la API crea las mismas tablas automáticamente al arrancar.

6. Iniciar el servidor:

   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
   ```

Con `--host 0.0.0.0` el servidor también atiende al emulador de Android (que usa `http://10.0.2.2:8000/`) y a un celular en la misma red Wi‑Fi.

Al arrancar por primera vez, si la base está vacía y `CARGAR_DATOS_DEMO=true`, se cargan datos de ejemplo: 5 categorías, 3 proveedores, 12 productos, 6 clientes, ventas y movimientos de inventario.

La documentación interactiva (Swagger) queda en **http://localhost:8000/docs**.

## Cuentas de prueba

| Rol | Correo | Contraseña |
|---|---|---|
| Administrador | `admin@luxmotos.com` | `Admin123*` |
| Empleado | `empleado@luxmotos.com` | `Empleado123*` |

El administrador puede eliminar registros; el empleado puede consultar, crear y editar.

## Otras bases de datos

Solo cambia `DATABASE_URL` en `.env`; el código no se modifica.

| Base | Ejemplo de `DATABASE_URL` |
|---|---|
| Neon / PostgreSQL | `postgresql+psycopg2://USUARIO:CLAVE@HOST.neon.tech/NOMBRE_BD?sslmode=require` |
| MySQL 8 | `mysql+pymysql://root:TU_CLAVE@localhost:3306/luxmotos_movil` (script opcional: `database/schema_mysql.sql`) |
| SQLite (pruebas rápidas) | `sqlite:///./luxmotos.db` |

## Endpoints

Todos, salvo registro y login, exigen el encabezado `Authorization: Bearer <token>`.

| Módulo | Método y ruta | Descripción |
|---|---|---|
| Autenticación | `POST /autenticacion/registro` | Crea una cuenta (rol empleado) |
| | `POST /autenticacion/login` | Inicia sesión y devuelve el token |
| | `GET /autenticacion/yo` | Datos del usuario con sesión |
| Panel | `GET /panel/estadisticas` | Indicadores del negocio |
| Productos | `GET /productos` | Lista de productos |
| | `GET /productos/{id}` | Detalle |
| | `POST /productos` | Crear |
| | `PUT /productos/{id}` | Editar |
| | `DELETE /productos/{id}` | Eliminar (solo administrador) |
| Categorías | `GET /categorias`, `GET /categorias/{id}` | Consultar |
| | `POST /categorias`, `PUT /categorias/{id}` | Crear y editar |
| | `DELETE /categorias/{id}` | Eliminar (solo administrador) |
| Proveedores | `GET /proveedores`, `GET /proveedores/{id}` | Consultar |
| | `POST /proveedores`, `PUT /proveedores/{id}` | Crear y editar |
| | `DELETE /proveedores/{id}` | Eliminar (solo administrador) |
| Clientes | `GET /clientes`, `GET /clientes/{id}` | Consultar |
| | `GET /clientes/{id}/compras` | Historial de compras del cliente |
| | `POST /clientes`, `PUT /clientes/{id}` | Crear y editar |
| | `DELETE /clientes/{id}` | Eliminar (solo administrador) |
| Inventario | `GET /inventario/movimientos` | Historial de entradas y salidas |
| | `POST /inventario/movimientos` | Registrar una entrada o salida de stock |

## Reglas de negocio

- **Stock suficiente:** una salida no puede superar las existencias → `400` "Stock insuficiente: solo quedan N unidades."
- **Datos únicos:** código de producto, nombre de categoría, documento de cliente y correo de usuario no se repiten → `409` ("Ya existe un producto con ese código.", "Ya existe una categoría con ese nombre.", "Ya existe un cliente con ese documento.", "Ese correo ya está registrado.").
- **Integridad al eliminar:** no se elimina una categoría con productos, un proveedor que surte productos ni un cliente con compras → `409` "No se puede eliminar: …".
- **Permisos:** solo el administrador elimina → `403` "Solo un administrador puede eliminar."
- **Sesión:** el token vence a los 30 minutos (`TOKEN_MINUTOS`) → `401` "Tu sesión venció. Inicia sesión de nuevo."
- **Credenciales:** `401` "Correo o contraseña incorrectos."
- **Inventario:** cada entrada o salida actualiza el stock del producto y guarda el stock resultante en el historial. El panel cuenta como *stock bajo* los productos con existencias mayores que cero e iguales o inferiores a su mínimo, y como *agotados* los de stock cero.

## Estructura (arquitectura por capas)

```
luxmotos-movil-backend/
├── app/
│   ├── main.py            # Crea la app, registra rutas y carga datos de ejemplo
│   ├── config/            # settings.py (variables de entorno) y database.py (motor y sesión)
│   ├── controller/        # Rutas HTTP (auth, panel, productos, categorías, proveedores, clientes, inventario)
│   ├── service/           # Reglas de negocio
│   ├── repository/        # Acceso a la base de datos
│   ├── model/             # Tablas (SQLAlchemy)
│   ├── dto/               # Esquemas de entrada y salida (Pydantic)
│   ├── exception/         # Excepciones propias y manejadores de errores
│   └── util/              # Seguridad (JWT, bcrypt), dependencias y datos de ejemplo
├── database/
│   ├── schema.sql         # Tablas para PostgreSQL / Neon
│   └── schema_mysql.sql   # Alternativa para MySQL
├── .env.example
├── requirements.txt
└── README.md
```

Flujo de una petición: **controller → service → repository → base de datos**. El controlador solo recibe y responde, el servicio aplica las reglas y el repositorio es el único que consulta la base.

## Formato de errores

Todos los errores devuelven JSON con un mensaje legible que la app muestra tal cual:

```json
{ "detail": "Stock insuficiente: solo quedan 3 unidades." }
```

| Código | Cuándo ocurre |
|---|---|
| 400 | Regla de negocio o dato inválido |
| 401 | Sin sesión, token vencido o credenciales incorrectas |
| 403 | Falta de permisos |
| 404 | El registro no existe |
| 409 | Duplicado o conflicto de integridad |
| 422 | Datos mal formados |