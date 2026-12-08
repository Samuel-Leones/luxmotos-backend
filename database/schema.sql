CREATE DATABASE IF NOT EXISTS luxmotos_movil CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE luxmotos_movil;

CREATE TABLE IF NOT EXISTS usuarios (
    id              INT AUTO_INCREMENT PRIMARY KEY,
    nombre          VARCHAR(100) NOT NULL,
    correo          VARCHAR(120) NOT NULL,
    contrasena_hash VARCHAR(100) NOT NULL,
    rol             VARCHAR(20)  NOT NULL DEFAULT 'EMPLEADO',
    activo          TINYINT(1)   NOT NULL DEFAULT 1,
    UNIQUE KEY uq_usuarios_correo (correo)
);

CREATE TABLE IF NOT EXISTS categorias (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    nombre      VARCHAR(80)  NOT NULL,
    descripcion VARCHAR(255) NOT NULL DEFAULT '',
    activo      TINYINT(1)   NOT NULL DEFAULT 1,
    UNIQUE KEY uq_categorias_nombre (nombre)
);

CREATE TABLE IF NOT EXISTS proveedores (
    id       INT AUTO_INCREMENT PRIMARY KEY,
    nombre   VARCHAR(120) NOT NULL,
    contacto VARCHAR(100) NOT NULL DEFAULT '',
    telefono VARCHAR(30)  NOT NULL DEFAULT '',
    correo   VARCHAR(120) NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS productos (
    id           INT AUTO_INCREMENT PRIMARY KEY,
    codigo       VARCHAR(40)   NOT NULL,
    nombre       VARCHAR(120)  NOT NULL,
    descripcion  TEXT          NULL,
    precio       DECIMAL(12,2) NOT NULL,
    stock        INT           NOT NULL DEFAULT 0,
    stock_minimo INT           NOT NULL DEFAULT 0,
    categoria_id INT           NOT NULL,
    proveedor_id INT           NULL,
    activo       TINYINT(1)    NOT NULL DEFAULT 1,
    UNIQUE KEY uq_productos_codigo (codigo),
    CONSTRAINT fk_productos_categoria FOREIGN KEY (categoria_id) REFERENCES categorias (id),
    CONSTRAINT fk_productos_proveedor FOREIGN KEY (proveedor_id) REFERENCES proveedores (id)
);

CREATE TABLE IF NOT EXISTS clientes (
    id        INT AUTO_INCREMENT PRIMARY KEY,
    nombre    VARCHAR(120) NOT NULL,
    documento VARCHAR(30)  NOT NULL,
    telefono  VARCHAR(30)  NOT NULL DEFAULT '',
    correo    VARCHAR(120) NOT NULL DEFAULT '',
    direccion VARCHAR(200) NOT NULL DEFAULT '',
    UNIQUE KEY uq_clientes_documento (documento)
);

CREATE TABLE IF NOT EXISTS ventas (
    id         INT AUTO_INCREMENT PRIMARY KEY,
    cliente_id INT           NOT NULL,
    fecha      DATETIME      NOT NULL,
    total      DECIMAL(12,2) NOT NULL,
    estado     VARCHAR(20)   NOT NULL DEFAULT 'PAGADA',
    CONSTRAINT fk_ventas_cliente FOREIGN KEY (cliente_id) REFERENCES clientes (id)
);

CREATE TABLE IF NOT EXISTS movimientos (
    id               INT AUTO_INCREMENT PRIMARY KEY,
    producto_id      INT          NOT NULL,
    usuario_id       INT          NULL,
    tipo             VARCHAR(10)  NOT NULL,           -- ENTRADA | SALIDA
    cantidad         INT          NOT NULL,
    stock_resultante INT          NOT NULL,
    motivo           VARCHAR(255) NOT NULL DEFAULT '',
    fecha            DATETIME     NOT NULL,
    CONSTRAINT fk_movimientos_producto FOREIGN KEY (producto_id) REFERENCES productos (id) ON DELETE CASCADE,
    CONSTRAINT fk_movimientos_usuario  FOREIGN KEY (usuario_id)  REFERENCES usuarios (id)
);
