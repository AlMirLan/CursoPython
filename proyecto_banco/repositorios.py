import sqlite3
from models import Usuario, Cuenta, Transaccion, Notificacion

class UsuarioRepository:

    # Constructor
    def __init__(self, db_name):
        """
        Constructor que almacena el nombre de la base de datos
        """
        self.db_name = db_name

    def _connect(self):
        """
        Realiza una conexión a la base de datos, fuerza el uso de las cláves foráneas y devuelve la conexión
        """
        conn = sqlite3.connect(self.db_name)
        conn.execute("PRAGMA foreign_keys = ON;")
        return conn

    def crear_usuario(self, usuario: Usuario):
        """
        Recibe un usuario y lo crea en la base de datos
        """
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO usuarios(nombre, contraseña, email, estado)
                VALUES (?, ?, ?, ?)
            ''', (
                usuario.nombre,
                usuario.contraseña,
                usuario.email,
                usuario.estado
            ))
            conn.commit()

    def obtener_por_id(self, usuario_id):
        """
        Devuelve el usuario buscado por su id
        """
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT id, nombre, contraseña, email, fecha_registro, ultimo_acceso, estado
                FROM usuarios
                WHERE id = ?
            ''', (usuario_id,))

            row = cursor.fetchone()

            if row:
                return Usuario(row[1], row[2], row[3], row[5], row[6], row[0])

            return None

    def obtener_por_email(self, usuario_email):
        """
        Devuelve el usuario buscado por el email
        """
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT id, nombre, contraseña, email, fecha_registro, ultimo_acceso, estado
                FROM usuarios
                WHERE email = ?
            ''', (usuario_email,))

            row = cursor.fetchone()

            if row:
                return Usuario(row[1], row[2], row[3], row[5], row[6], row[0])

            return None

    def actualizar_usuario(self, usuario_id, usuario: Usuario):
        """
        Actualiza un usuario con el proporcionado como argumento
        """
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE usuarios
                SET nombre = ?, contraseña = ?, email = ?, ultimo_acceso = ?, estado = ?
                WHERE id = ?
            ''', (
                usuario.nombre,
                usuario.contraseña,
                usuario.email,
                usuario.ultimo_acceso,
                usuario.estado,
                usuario_id
            ))
            conn.commit()

    def eliminar_usuario(self, usuario_id):
        """
        Elimina el usuario pasado por argumento
        """
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM usuarios WHERE id = ?', (usuario_id,))
            conn.commit()

    def actualizar_ultimo_acceso(self, usuario_id):
        """
        Actualiza con el último acceso del usuario
        """
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE usuarios
                SET ultimo_acceso = datetime('now', 'localtime')
                WHERE id = ?
""", (usuario_id,))
            
            conn.commit()

class CuentaRepository:

    def __init__(self, db_name):
        """
        Constructor que almacena el nombre de la base de datos
        """
        self.db_name = db_name

    def _connect(self):
        """
        Realiza una conexión a la base de datos, fuerza el uso de las cláves foráneas y devuelve la conexión
        """
        conn = sqlite3.connect(self.db_name)
        conn.execute("PRAGMA foreign_keys = ON;")
        return conn

    def crear_cuenta(self, cuenta: Cuenta):
        """
        Crea una cuenta con la cuenta recibida como argumento
        """
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO cuentas(usuario_id, tipo, saldo)
                VALUES (?, ?, ?)
            ''', (
                cuenta.usuario_id,
                cuenta.tipo,
                cuenta.saldo,
            ))
            conn.commit()

    def obtener_por_id(self, cuenta_id):
        """
        Devuelve la cuenta solicitada con el id
        """
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT id, usuario_id, tipo, saldo, fecha_creacion
                FROM cuentas
                WHERE id = ?
            ''', (cuenta_id,))

            row = cursor.fetchone()

            if row:
                return Cuenta(row[1], row[2], row[3], row[0])

            return None

    def obtener_por_usuario(self, usuario_id):
        """
        Devuelve todas las cuentas que pertenecen al usuario dado por argumento
        """
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT id, usuario_id, tipo, saldo, fecha_creacion
                FROM cuentas
                WHERE usuario_id = ?
            ''', (usuario_id,))

            rows = cursor.fetchall()

            return [Cuenta(row[1], row[2], row[3], row[0]) for row in rows]

    def actualizar_cuenta(self, cuenta_id, cuenta: Cuenta):
        """
        Actualiza una cuenta con la porporcionada por argumentos
        """
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE cuentas
                SET usuario_id = ?, tipo = ?, saldo = ?
                WHERE id = ?
            ''', (
                cuenta.usuario_id,
                cuenta.tipo,
                cuenta.saldo,
                cuenta_id
            ))
            conn.commit()

    def eliminar_cuenta(self, cuenta_id):
        """
        Elimina una cuenta dada como argumento
        """
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM cuentas WHERE id = ?', (cuenta_id,))
            conn.commit()

class TransaccionRepository:

    # Constructor
    def __init__(self, db_name):
        """
        Constructor que almacena el nombre de la base de datos
        """
        self.db_name = db_name

    def _connect(self):
        """
        Realiza una conexión a la base de datos, fuerza el uso de las cláves foráneas y devuelve la conexión
        """
        conn = sqlite3.connect(self.db_name)
        conn.execute("PRAGMA foreign_keys = ON;")
        return conn

    def crear_transaccion(self, transaccion: Transaccion):
        """
        Crea una transacción con los datos de la dada por argumento
        """
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO transacciones(cuenta_id, tipo, monto, descripcion, destinatario_id)
                VALUES (?, ?, ?, ?, ?)
            ''', (
                transaccion.cuenta_id,
                transaccion.tipo,
                transaccion.monto,
                transaccion.descripcion,
                transaccion.destinatario_id
            ))
            conn.commit()

    def obtener_por_id(self, transaccion_id):
        """
        Devuelve una transacción buscada por id
        """
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT id, cuenta_id, tipo, monto, fecha, descripcion, destinatario_id
                FROM transacciones
                WHERE id = ?
            ''', (transaccion_id,))

            row = cursor.fetchone()

            if row:
                return Transaccion(row[1], row[2], row[3], row[5], row[6], row[4])

            return None

    def obtener_por_cuenta(self, cuenta_id):
        """
        Devuelve las transacciones que realizadas desde la cuenta dada por id
        """
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT *
                FROM transacciones
                WHERE cuenta_id = ?
                ORDER BY fecha DESC
            ''', (cuenta_id,))

            rows = cursor.fetchall()

            transacciones = []

            for row in rows:
                transacciones.append(Transaccion(row[1], row[2], row[3], row[5], row[6], row[4]))
            
            return transacciones

    def obtener_recibidas(self, cuenta_id):
        """
        Devuelve todas las transferencias recibidas por la cuenta dada como argumento
        """
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT id, cuenta_id, tipo, monto, fecha, descripcion, destinatario_id
                FROM transacciones
                WHERE destinatario_id = ?
                ORDER BY fecha DESC
            ''', (cuenta_id,))

            rows = cursor.fetchall()

            transacciones = []

            for row in rows:
                transacciones.append(Transaccion(row[1], row[2], row[3], row[5], row[6], row[4]))
                
            return transacciones

    def eliminar_transaccion(self, transaccion_id): # La uso para hacer pruebas
        """
        Elimina la transacción dada por argumento
        """
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM transacciones WHERE id = ?', (transaccion_id,))
            conn.commit()

class NotificacionRepository:

    # Constructor
    def __init__(self, db_name):
        """
        Constructor que almacena el nombre de la base de datos
        """
        self.db_name = db_name

    def _connect(self):
        """
        Realiza una conexión a la base de datos, fuerza el uso de las cláves foráneas y devuelve la conexión
        """
        conn = sqlite3.connect(self.db_name)
        conn.execute("PRAGMA foreign_keys = ON;")
        return conn

    def crear_notificacion(self, notificacion: Notificacion):
        """
        Crea una notificación con los datos de la recibida como argumento
        """
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO notificaciones(usuario_id, mensaje, estado)
                VALUES (?, ?, ?)
            ''', (
                notificacion.usuario_id,
                notificacion.mensaje,
                notificacion.estado
            ))
            conn.commit()

    def obtener_por_id(self, notificacion_id):
        """
        Devuelve una notificación buscada por su id
        """
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT id, usuario_id, mensaje, fecha, estado
                FROM notificaciones
                WHERE id = ?
            ''', (notificacion_id,))

            row = cursor.fetchone()

            if row:
                return Notificacion(row[1], row[2], row[4], row[0], row[3])

            return None

    def obtener_por_usuario(self, usuario_id):
        """
        Devuelve todas las notificaciones del usuario dado como argumento
        """
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT id, usuario_id, mensaje, fecha, estado
                FROM notificaciones
                WHERE usuario_id = ?
                ORDER BY fecha DESC
            ''',(usuario_id,))

            rows = cursor.fetchall()
            notificaciones = []

            for row in rows:
                notificaciones.append(Notificacion(row[1], row[2], row[4], row[0], row[3]))

            return notificaciones

    def marcar_como_enviada(self, notificacion_id):
        """
        Cambia el estado de una notificación a 'enviada'
        """
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE notificaciones
                SET estado = 'enviado'
                WHERE id = ?
            ''', (notificacion_id,))
            conn.commit()

    def eliminar_notificacion(self, notificacion_id): # Solo la uso para pruebas
        """
        Elimina una notificación dada como argumento
        """
        with self._connect() as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM notificaciones WHERE id = ?', (notificacion_id,))
            conn.commit()