from models import Transaccion, Notificacion

class UsuarioService:
   
    # Constructor
    def __init__(self, usuario_repo):
        """
        Constructor que recibe un UsuarioRepository como argumento
        """
        self.usuario_repo = usuario_repo

    def registrar_usuario(self, usuario):
        """
        Crea un usuario en la base de datos si no existe el email proporcionado
        """

        if not usuario.nombre.strip():
            raise ValueError("El nombre no puede estar vacío.")

        # Comprueba si existe un usuario con ese email
        existente = self.usuario_repo.obtener_por_email(usuario.email)
        if existente:
            raise ValueError("El email ya está registrado.")
        
        # Crea el usuario
        self.usuario_repo.crear_usuario(usuario)
    
    def cambiar_contraseña(self, usuario_id, nueva_contraseña): # No he implementado un botón para esto, solo he hecho pruebas
        """
        Cambia la contraseña de un usuario existente
        """

        # Almacena el usuario buscado por id
        usuario = self.usuario_repo.obtener_por_id(usuario_id)

        if not usuario:
            raise ValueError("Usuario no encontrado")
        
        # Almacena la nueva contraseña en los datos del usuario
        usuario.contraseña = nueva_contraseña

        # Actualizamos los datos del usuario
        self.usuario_repo.actualizar_usuario(usuario_id, usuario)

class CuentaService:
    
    def __init__(self, cuenta_repo):
        """
        Constructor que recibe un CuentaRepository como argumento
        """
        self.cuenta_repo = cuenta_repo

    def crear_cuenta(self, cuenta):
        """
        Crea una cuenta con la cuenta pasada como argumento
        """
        self.cuenta_repo.crear_cuenta(cuenta)

    def obtener_cuentas_usuario(self, usuario_id):
        """
        Devuelve todas las cuentas que pertenecen al usuario dado como argumento
        """
        return self.cuenta_repo.obtener_por_usuario(usuario_id)
    
class TransaccionService:
    
    def __init__(self, cuenta_repo, transaccion_repo, notificacion_repo):
        """
        Constructor que recibe una CuentaRepository, TransaccionRepository y NotificacionRepository como argumentos
        """
        self.cuenta_repo = cuenta_repo
        self.transaccion_repo = transaccion_repo
        self.notificacion_repo = notificacion_repo

    # Depósito
    def depositar(self, cuenta_id, monto):
        """
        Actualiza aumentando el saldo de una cuenta con el monto recibido
        """

        # Comprobamos si existe la cuenta dado por id y la almacenamos en caso de existir
        cuenta = self.cuenta_repo.obtener_por_id(cuenta_id)
        if not cuenta:
            raise ValueError("Cuenta no encontrada.")
        
        # Si la cantidad no es un valor válido lo indicamos
        if monto <= 0:
            raise ValueError("Cantidad no válida.")
        
        # Añadimos el dinero y actualizamos la cuenta
        cuenta.saldo += monto
        self.cuenta_repo.actualizar_cuenta(cuenta_id, cuenta)

        # Creamos la transacción
        transaccion = Transaccion(cuenta_id, "deposito", monto, "Depósito", None)
        self.transaccion_repo.crear_transaccion(transaccion)

    # Retiro
    def retirar(self, cuenta_id, monto):
        """
        Actualiza restando del saldo de una cuenta con el monto recibido
        """
        # Comprobamos si existe la cuenta dado por id y la almacenamos en caso de existir
        cuenta = self.cuenta_repo.obtener_por_id(cuenta_id)
        if not cuenta:
            raise ValueError("Cuenta no encontrada.")
        
         # Si la cantidad no es un valor válido lo indicamos
        if monto <= 0:
            raise ValueError("Cantidad no válida.")

        # Si el saldo no es suficiente lo indicamos
        if cuenta.saldo < monto:
            raise ValueError("Saldo insuficiente.")
        
        # Retiramos el dinero de la cuenta y la actualizamos
        cuenta.saldo -= monto
        self.cuenta_repo.actualizar_cuenta(cuenta_id, cuenta)

        # Creamos la transacción
        transaccion = Transaccion(cuenta_id, "retiro", monto, "Retiro", None)
        self.transaccion_repo.crear_transaccion(transaccion)

    # Transferencia
    def transferir(self, origen_id, destino_id, monto):
        """
        Realiza el movimiento de dinero de una cuenta a otra
        """

        # Si el origen y destino son los mismos, lo indicamos
        if origen_id == destino_id:
            raise ValueError("La cuenta de origen y destino no pueden ser la misma.")

        # Almacenamos las cuentas de origen y destino
        cuenta_origen = self.cuenta_repo.obtener_por_id(origen_id)
        cuenta_destino = self.cuenta_repo.obtener_por_id(destino_id)

        # Si no se encuentra alguna de las cuentas se indica con un mensaje emergente
        if not cuenta_origen or not cuenta_destino:
            raise ValueError("Cuenta no encontrada.")
        
        # Si se intenta transferir más dinero del disponible también lo indicamos
        if cuenta_origen.saldo < monto:
            raise ValueError("Saldo insuficiente.")
        
        # Ajustamos los saldos
        cuenta_origen.saldo -= monto
        cuenta_destino.saldo += monto

        # Actualizamos las cuentas
        self.cuenta_repo.actualizar_cuenta(origen_id, cuenta_origen)
        self.cuenta_repo.actualizar_cuenta(destino_id, cuenta_destino)

        # Creamos la transacción y la notificación
        transaccion = Transaccion(origen_id, "transferencia", monto, "Transferencia", destino_id)
        self.transaccion_repo.crear_transaccion(transaccion)
        notificacion = Notificacion(cuenta_destino.usuario_id, f"Has recibido una transferencia de {monto}€", "pendiente")
        self.notificacion_repo.crear_notificacion(notificacion)

class NotificacionService:
    
    def __init__(self, notificacion_repo):
        """
        Constructor que recibe un NotificacionRepository como argumento
        """
        self.notificacion_repo = notificacion_repo
    
    def crear_notificacion(self, notificacion):
        """
        Crea una notificación usando la proporcionada como argumento
        """
        self.notificacion_repo.crear_notificacion(self, notificacion)

    def obtener_notificaciones_usuario(self, usuario_id):
        """
        Devuelve las notificaciones que pertenecen a un usuario o una lista vacía
        """
        return self.notificacion_repo.obtener_por_usuario(usuario_id) or []

    def marcar_como_enviada(self, notificacion_id):
        """
        Marca una notificación como enviada
        """
        self.notificacion_repo.marcar_como_enviada(notificacion_id)