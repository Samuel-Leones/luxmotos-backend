from datetime import datetime, timedelta

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.model import Categoria, Cliente, Movimiento, Producto, Proveedor, Usuario, Venta
from app.util.security import hashear

ADMIN = ("Administrador LuxMotos", "admin@luxmotos.com", "Admin123*", "ADMINISTRADOR")
EMPLEADO = ("Empleado LuxMotos", "empleado@luxmotos.com", "Empleado123*", "EMPLEADO")


def cargar_datos_demo(db: Session) -> None:
    if db.scalar(select(Usuario.id).limit(1)) is not None:
        return

    usuarios = [Usuario(nombre=n, correo=c, contrasena_hash=hashear(p), rol=r) for n, c, p, r in (ADMIN, EMPLEADO)]
    db.add_all(usuarios)

    cats = {
        n: Categoria(nombre=n, descripcion=d)
        for n, d in [
            ("Cascos", "Cascos y protección para el piloto"),
            ("Llantas", "Llantas y neumáticos"),
            ("Lubricantes", "Aceites y lubricantes"),
            ("Frenos", "Pastillas, discos y bandas"),
            ("Accesorios", "Espejos, guayas, luces y más"),
        ]
    }
    provs = {
        n: Proveedor(nombre=n, contacto=c, telefono=t, correo=e)
        for n, c, t, e in [
            ("Distribuidora Caribe Motos", "Carlos Mejía", "3001112233", "ventas@caribemotos.co"),
            ("Auteco Repuestos", "Laura Pérez", "3004445566", "pedidos@autecorepuestos.co"),
            ("Lubricantes del Norte", "Andrés Gómez", "3007778899", "info@lubrinorte.co"),
        ]
    }
    db.add_all(list(cats.values()) + list(provs.values()))
    db.flush()

    P = "Distribuidora Caribe Motos"
    A = "Auteco Repuestos"
    L = "Lubricantes del Norte"
    productos = [
        ("CAS-001", "Casco integral negro", "Casco integral certificado, talla M", 189000, 14, 5, "Cascos", P),
        ("CAS-002", "Casco abatible blanco", "Casco modular con visor solar", 259000, 4, 5, "Cascos", P),
        ("LLA-001", "Llanta 90/90-17 trasera", "Llanta para moto de 125 a 160 cc", 145000, 20, 6, "Llantas", A),
        ("LLA-002", "Llanta 80/100-18 delantera", "Llanta delantera todo terreno", 132000, 3, 6, "Llantas", A),
        ("LUB-001", "Aceite 20W-50 1 litro", "Aceite mineral para motor 4 tiempos", 32000, 48, 15, "Lubricantes", L),
        ("LUB-002", "Aceite sintético 10W-40", "Aceite sintético alto rendimiento", 58000, 0, 10, "Lubricantes", L),
        ("FRE-001", "Pastillas de freno delanteras", "Juego de pastillas semimetálicas", 28000, 25, 8, "Frenos", A),
        ("FRE-002", "Disco de freno 220 mm", "Disco delantero en acero", 96000, 7, 4, "Frenos", A),
        ("ACC-001", "Espejo retrovisor derecho", "Espejo universal rosca 10 mm", 24000, 30, 10, "Accesorios", P),
        ("ACC-002", "Guaya de acelerador", "Guaya con funda para 125 cc", 15000, 2, 8, "Accesorios", P),
        ("ACC-003", "Kit de luces LED", "Luces LED delanteras 6000K", 78000, 12, 5, "Accesorios", None),
        ("ACC-004", "Cadena de transmisión 428", "Cadena reforzada 120 eslabones", 69000, 9, 5, "Accesorios", A),
    ]
    prods = []
    for cod, nom, desc, precio, stock, minimo, cat, prov in productos:
        prods.append(
            Producto(
                codigo=cod, nombre=nom, descripcion=desc, precio=precio, stock=stock, stock_minimo=minimo,
                categoria_id=cats[cat].id, proveedor_id=provs[prov].id if prov else None,
            )
        )
    db.add_all(prods)

    clientes = [
        Cliente(nombre="Juan Pérez", documento="1001234567", telefono="3101234567", correo="juan@correo.com", direccion="Cra 43 #50-12, Barranquilla"),
        Cliente(nombre="María Rodríguez", documento="1002345678", telefono="3112345678", correo="maria@correo.com", direccion="Cl 72 #38-20, Barranquilla"),
        Cliente(nombre="Carlos Gómez", documento="1003456789", telefono="3123456789", correo="", direccion="Soledad, Atlántico"),
        Cliente(nombre="Ana Martínez", documento="1004567890", telefono="3134567890", correo="ana@correo.com", direccion=""),
        Cliente(nombre="Luis Herrera", documento="1005678901", telefono="", correo="", direccion="Malambo, Atlántico"),
        Cliente(nombre="Taller El Piñón", documento="900123456", telefono="3156789012", correo="taller@elpinon.co", direccion="Cl 30 #15-40, Barranquilla"),
    ]
    db.add_all(clientes)
    db.flush()

    ahora = datetime.now()
    ventas = [
        (0, 1, 221000), (1, 2, 145000), (2, 3, 64000), (0, 5, 189000), (5, 6, 412000),
        (3, 9, 96000), (1, 12, 58000), (5, 20, 530000), (4, 28, 32000), (2, 40, 270000),
    ]
    for ci, dias, total in ventas:
        db.add(Venta(cliente_id=clientes[ci].id, fecha=ahora - timedelta(days=dias), total=total, estado="PAGADA"))

    admin = usuarios[0]
    movs = [
        (0, "ENTRADA", 10, "Compra a proveedor", 14, 8), (0, "SALIDA", 2, "Venta mostrador", 14, 6),
        (3, "SALIDA", 4, "Venta mostrador", 3, 4), (5, "SALIDA", 6, "Venta a taller", 0, 3),
        (9, "SALIDA", 5, "Venta mostrador", 2, 2), (4, "ENTRADA", 24, "Compra a proveedor", 48, 1),
    ]
    for pi, tipo, cant, motivo, resultante, dias in movs:
        db.add(Movimiento(producto_id=prods[pi].id, usuario_id=admin.id, tipo=tipo, cantidad=cant,
                          stock_resultante=resultante, motivo=motivo, fecha=ahora - timedelta(days=dias)))
    db.commit()
