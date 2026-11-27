import hashlib

class AuthService:

    def __init__(self, usuario_repo):
        """
        Constructor del servicio de autentificación
        """
        self.usuario_repo = usuario_repo

    # Función interna para encriptar la contraseña
    def _hash_password(self, contraseña):
        """
        Recibe una contraseña y la devuelve encriptada
        """
        return hashlib.sha256(contraseña.encode()).hexdigest()
    
    def registrar(self, usuario):
        """
        Registra un usuario si no existe previamente en la BBDD
        """

        # Comprobamos si existe el usuario
        existente = self.usuario_repo.obtener_por_email(usuario.email)
        
        # Si existe lo indicamos
        if existente:
            raise ValueError("El usuario ya existe.")

        # Ciframos la contraseña
        usuario.contraseña = self._hash_password(usuario.contraseña)
        
        # Creamos el usuario en la BBDD
        self.usuario_repo.crear_usuario(usuario)

    def login(self, email, contraseña):
        """
        Comprueba si el usuario existe y realiza el login.
        Devuelve el usuario
        """
        # Comprobamos si el email está en la BBDD
        usuario = self.usuario_repo.obtener_por_email(email)

        # Si no lo está, lo indicamos
        if not usuario:
            raise ValueError("Usuario no registrado.")
        
        # Ciframos la contraseña introducida
        contraseña_hash = self._hash_password(contraseña)

        # Si la contraseña introducida coincide con la del email asociado, actualizamos el último acceso, devolvemos el usuario y sino indicamos que
        # la contraseña es incorrecta
        if usuario.contraseña == contraseña_hash:
            self.usuario_repo.actualizar_ultimo_acceso(usuario.id)
            return usuario
        else:
            raise ValueError("Contraseña incorrecta.")