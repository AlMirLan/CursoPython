from datetime import datetime # Para las fechas de las tablas
import re # Para la comprobación del formato del email

# Clase usuario
class Usuario():

    # Constructor
    def __init__(self, nombre, contraseña, email, ultimo_acceso = None, estado = 'activo', id = None, fecha = None):
        """
        Constructor de la clase Usuario
        """
        self.__id = id
        self.nombre = nombre
        self.contraseña = contraseña
        self.email = email
        self.__fecha_registro = fecha
        self.__ultimo_acceso = ultimo_acceso
        self.__estado = estado

    # GETTERS
    @property
    def nombre(self):
        """
        Devuelve el nombre del usuario
        """
        return self.__nombre
    
    @property
    def contraseña(self):
        """
        Devuelve la contraseña del usuario
        """
        return self.__contraseña
    
    @property
    def email(self):
        """
        Devuelve el email del usuario
        """
        return self.__email
    
    @property
    def fecha_registro(self):
        """
        Devuelve la fecha de registro del usuario
        """
        return self.__fecha_registro
    
    @property
    def ultimo_acceso(self):
        """
        Devuelve el último acceso del usuario
        """
        return self.__ultimo_acceso
    
    @property
    def estado(self):
        """
        Devuelve el estado del usuario
        """
        return self.__estado
    
    @property
    def id(self):
        """
        Devuelve el id del usuario
        """
        return self.__id

    # SETTERS
    @nombre.setter
    def nombre(self, nuevo_nombre):
        """
        Establece el nuevo nombre del usuario
        """
        if not nuevo_nombre.strip():
            raise ValueError("El nombre no puede estar vacío.")
        
        self.__nombre = nuevo_nombre
        
    @contraseña.setter
    def contraseña(self, nueva_contraseña):
        """
        Establece la nueva contraseña del usuario
        """
        if not nueva_contraseña.strip():
            raise ValueError ("La contraseña no puede estar vacía.")

        if hasattr(self, "_Usuario__contraseña"):
            if nueva_contraseña == self.__contraseña:
                raise ValueError ("La nueva contraseña es igual a la anterior.")
           
        
        self.__contraseña = nueva_contraseña

    @email.setter
    def email(self, nuevo_email):
        """
        Establece el nuevo email del usuario
        """
        if not nuevo_email.strip():
            raise ValueError("El email no puede estar vacío.")
        
        regex = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        if re.match(regex, nuevo_email):
            self.__email = nuevo_email
        else:
            raise ValueError("El email no tiene un formato válido")

    @ultimo_acceso.setter
    def ultimo_acceso(self, nuevo_acceso):
        """
        Establece el último acceso del usuario
        """
        self.__ultimo_acceso = nuevo_acceso

    @estado.setter
    def estado(self, nuevo_estado):
        """
        Establece el nuevo estado del usuario
        """
        if nuevo_estado not in ('activo', 'suspendido'):
            raise ValueError("Estado no válido.")
        self.__estado = nuevo_estado

class Cuenta():
    
    # Constructor
    def __init__(self, usuario_id, tipo, saldo, id = None, fecha = None):
        """
        Constructor de la clase Cuenta
        """
        self.__id = id
        self.usuario_id = usuario_id
        self.tipo = tipo
        self.saldo = saldo
        self.__fecha_creacion = fecha

    # GETTERS
    @property
    def usuario_id(self):
        """
        Devuelve el id de la cuenta
        """
        return self.__usuario_id
    
    @property
    def tipo(self):
        """
        Devuelve el tipo de la cuenta
        """
        return self.__tipo
    
    @property
    def saldo(self):
        """
        Devuelve el saldo de la cuenta
        """
        return self.__saldo
    
    @property
    def fecha_creacion(self):
        """
        Devuelve la fecha de creación de la cuenta
        """
        return self.__fecha_creacion
    
    @property
    def id(self):
        """
        Devuelve el id de la cuenta
        """
        return self.__id

    # SETTERS
    @usuario_id.setter # Método por si una cuenta cambia de propietario
    def usuario_id(self, nuevo_id):
        """
        Establece el nuevo id de usuario de la cuenta
        """
        self.__usuario_id = nuevo_id

    @tipo.setter
    def tipo(self, nuevo_tipo):
        """
        Establece el nuevo tipo de la cuenta
        """
        if nuevo_tipo in ('ahorros', 'corriente'):
            self.__tipo = nuevo_tipo
        else:
            raise ValueError("Tipo de cuenta no válido.")
    
    @saldo.setter # Usado solo para pruebas
    def saldo(self, nuevo_saldo):
        """
        Establece el nuevo saldo de la cuenta
        """
        self.__saldo = nuevo_saldo

class Transaccion():
    
    # Constructor
    def __init__(self, cuenta_id, tipo, monto, descripcion = None, destinatario_id = None, fecha = None):
        """
        Constructor de la clase Transaccion
        """
        self.cuenta_id = cuenta_id
        self.tipo = tipo
        self.monto = monto
        self.__descripcion = descripcion
        self.__destinatario_id = destinatario_id
        self.__fecha = fecha or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # GETTERS
    @property
    def cuenta_id(self):
        """
        Devuelve el id de la cuenta asociada a la transacción
        """
        return self.__cuenta_id
    
    @property
    def tipo(self):
        """
        Devuelve el tipo de la transacción
        """
        return self.__tipo
    
    @property
    def monto(self):
        """
        Devuelve el monto de la transacción
        """
        return self.__monto
    
    @property
    def descripcion(self):
        """
        Devuelve la descripción de la transacción
        """
        return self.__descripcion
    
    @property
    def destinatario_id(self):
        """
        Devuelve el id del destinatario de la transacción
        """
        return self.__destinatario_id
    
    @property
    def fecha(self):
        """
        Devuelve la fecha de la transacción
        """
        return self.__fecha

    # SETTERS
    @cuenta_id.setter
    def cuenta_id(self, nuevo_id):
        """
        Establece el nuevo id d ela cuenta
        """
        self.__cuenta_id = nuevo_id

    @descripcion.setter
    def descripcion(self, nueva_descripcion):
        """
        Establece la nueva descripción de la transacción
        """
        self.__descripcion = nueva_descripcion

    @monto.setter
    def monto(self, nuevo_monto):
        """
        Establece una nueva cantidad en la transacción
        """
        try:
            valor = float(nuevo_monto)
            if valor <= 0:
                raise ValueError("El monto debe ser mayor a 0.")
            self.__monto = valor
        except (ValueError, TypeError):
            raise ValueError("El monto debe ser un número válido.")

    @tipo.setter
    def tipo(self, nuevo_tipo):
        """
        Establece el nuevo tipo en la transacción
        """
        if nuevo_tipo in ('deposito', 'retiro', 'transferencia'):
            self.__tipo = nuevo_tipo
        else:
            raise ValueError("Tipo de transacción no válido.")

class Notificacion():
    
    # Constructor
    def __init__(self, usuario_id, mensaje, estado = 'pendiente', id = None, fecha = None):
        """
        Constructor de la clase Notificacion
        """
        self.__usuario_id = usuario_id
        self.__mensaje = mensaje
        self.__fecha = fecha
        self.__estado = estado
        self.__id = id

    # GETTERS
    @property
    def usuario_id(self):
        """
        Devuelve el id del usuario
        """
        return self.__usuario_id
    
    @property
    def mensaje(self):
        """
        Devuelve el mensaje de la notificación
        """
        return self.__mensaje
    
    @property
    def fecha(self):
        """
        Devuelve la fecha de la notificación
        """
        return self.__fecha
    
    @property
    def estado(self):
        """
        Devuelve el estado de la notificación
        """
        return self.__estado
    
    @property
    def id(self):
        """
        Devuelve el id de la notificacion
        """
        return self.__id

    # SETTERS
    @usuario_id.setter # No debería usarse pero la he creado por si la necesito para pruebas
    def usuario_id(self, nuevo_id):
        """
        Establece un nuevo id de usuario para la notificación
        """
        self.__usuario_id = nuevo_id

    @mensaje.setter # No debería usarse pero la he creado por si la necesito para pruebas
    def mensaje(self, nuevo_mensaje):
        """
        Establece un nuevo mensaje para la notificación
        """
        self.__mensaje = nuevo_mensaje
    
    @estado.setter
    def estado(self, nuevo_estado):
        """
        Establece un nuevo estado para la notificación
        """
        if nuevo_estado in ('enviado', 'pendiente'):
            self.__estado = nuevo_estado
        else:
            raise ValueError("Estado no válido")
