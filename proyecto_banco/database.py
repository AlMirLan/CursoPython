import sqlite3

# Almacenamos el nombre de la BBDD
db_name = "proyecto_banco.db"

def inicializar_db():
    # Creamos las tablas
    with sqlite3.connect(db_name) as conn:
            cursor = conn.cursor()

            # Forzamos el uso de las foreign keys que en sqlite no viene por defecto activado
            cursor.execute("PRAGMA foreign_keys = ON")

            # Tabla Usuarios
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS usuarios(
                        id INTEGER PRIMARY KEY,
                        nombre TEXT NOT NULL,
                        contraseña TEXT NOT NULL,
                        email TEXT NOT NULL UNIQUE,
                        fecha_registro TIMESTAMP DEFAULT (datetime('now', 'localtime')),
                        ultimo_acceso TIMESTAMP DEFAULT (datetime('now', 'localtime')),
                        estado TEXT NOT NULL CHECK (estado IN ('activo', 'suspendido'))
                        )
    ''')

            # Tabla Cuentas
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS cuentas(
                        id INTEGER PRIMARY KEY,
                        usuario_id INTEGER NOT NULL,
                        tipo TEXT CHECK (tipo IN ('ahorros', 'corriente')),
                        saldo DECIMAL DEFAULT 0,
                        fecha_creacion TIMESTAMP DEFAULT (datetime('now', 'localtime')),
                        FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE
                        )
    ''')
            
            # Table Transacciones
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS transacciones(
                        id INTEGER PRIMARY KEY,
                        cuenta_id INTEGER NOT NULL,
                        tipo TEXT CHECK (tipo IN ('deposito', 'retiro', 'transferencia')),
                        monto DECIMAL NOT NULL,
                        fecha TIMESTAMP DEFAULT (datetime('now', 'localtime')),
                        descripcion TEXT,
                        destinatario_id INTEGER,
                        FOREIGN KEY (cuenta_id) REFERENCES cuentas(id) ON DELETE CASCADE,
                        FOREIGN KEY (destinatario_id) REFERENCES cuentas(id) ON DELETE CASCADE
                        )
    ''')
            
            # Table Notificaciones
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS notificaciones(
                        id INTEGER PRIMARY KEY,
                        usuario_id INTEGER NOT NULL,
                        mensaje TEXT NOT NULL,
                        fecha TIMESTAMP DEFAULT (datetime('now', 'localtime')),
                        estado TEXT CHECK (estado IN ('enviado', 'pendiente')),
                        FOREIGN KEY (usuario_id) REFERENCES usuarios(id) ON DELETE CASCADE
                        )
    ''')

