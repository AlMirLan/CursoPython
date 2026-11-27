import tkinter as tk
from tkinter import messagebox

from repositorios import UsuarioRepository, CuentaRepository, TransaccionRepository, NotificacionRepository
from servicios import UsuarioService, CuentaService, TransaccionService, NotificacionService
from auth import AuthService

from models import Usuario, Cuenta

# Variable constante, nombre de la BBDD
DB_NAME = "proyecto_banco.db"

class BancoApp:

    def __init__(self):
        """
        Constructor del programa principal
        """

        # Creamos una ventana con título y dimensiones mínimas
        self.root = tk.Tk()
        self.root.title("Banco App")
        self.root.geometry("800x600")
        self.root.minsize(700,500)

        # Creamos una variable para almacenar al usuario actual cuando haga "login"
        self.usuario_actual = None

        # Creamos los repositorios
        self.usuario_repo = UsuarioRepository(DB_NAME)
        self.cuenta_repo = CuentaRepository(DB_NAME)
        self.transaccion_repo = TransaccionRepository(DB_NAME)
        self.notificacion_repo = NotificacionRepository(DB_NAME)

        # Creamos los servicios
        self.usuario_service = UsuarioService(self.usuario_repo)
        self.cuenta_service = CuentaService(self.cuenta_repo)
        self.transaccion_service = TransaccionService(self.cuenta_repo, self.transaccion_repo, self.notificacion_repo)
        self.notificacion_service = NotificacionService(self.notificacion_repo)
        self.auth_service = AuthService(self.usuario_repo)

        # Mostramos la pantalla de login
        self.mostrar_login()

    def run(self):
        """
        Ejecuta el programa principal
        """
        self.root.mainloop()

    def mostrar_login(self):
        """
        Muestra la pantalla de login
        """

        # Limpiamos la pantalla
        self.limpiar_pantalla()

        # Frame Principal
        frame = tk.Frame(self.root)
        frame.pack(expand=True)

        # Título
        tk.Label(frame, text="Bienvenido al Proyecto Banco", font=("Arial", 20, "bold")).pack(pady=20)

        # Email y cuadro de texto
        tk.Label(frame, text="Email", font=("Arial", 12, "bold")).pack(pady=5)
        self.email_entry = tk.Entry(frame, width=35)
        self.email_entry.pack(pady=5)

        # Contraseña y cuadro de texto
        tk.Label(frame, text="Contraseña", font=("Arial", 12, "bold")).pack(pady=5)
        self.password_entry = tk.Entry(frame, show="*", width=35)
        self.password_entry.pack(pady=5)

        # Botones Login y Reistrarse
        tk.Button(frame, text="Login", command=self.login, font=("Arial", 11, "bold")).pack(fill="x", padx=80, pady=10)
        tk.Button(frame, text="Registrarse", command=self.mostrar_registro, font=("Arial", 11, "bold")).pack(fill="x", padx=80, pady=5)
    
    def login(self):
        """
        Realiza el login con sus comprobaciones
        """

        # Capturamos los datos introducidos
        email = self.email_entry.get()
        password = self.password_entry.get()

        try:

            # Comprueba si el usuario existe y los datos son correctos
            usuario = self.auth_service.login(email, password)

            # Almacena el usuario en la variable usuario_actual
            self.usuario_actual = usuario

            # Mostramos un mensaje de éxito
            messagebox.showinfo("Éxito", "Login Correcto")

            # Mostramos el menú principal
            self.mostrar_menu_principal()

        except Exception as error:
            messagebox.showerror("Error", str(error))
   
    def mostrar_registro(self):
        """
        Muestra la pantalla para registrarse
        """

        # Limpiamos la pantalla
        self.limpiar_pantalla()

        # Frame Principal
        frame = tk.Frame(self.root)
        frame.pack(expand=True)

        # Título
        tk.Label(frame, text="Registro", font=("Arial", 20, "bold")).pack(pady=20)

        # Nombre y cuadro de texto
        tk.Label(frame, text="Nombre", font=("Arial", 12, "bold")).pack(pady=5)
        self.nombre_entry = tk.Entry(frame, width=35)
        self.nombre_entry.pack(pady=5)

        # Email y cuadro de texto
        tk.Label(frame, text="Email", font=("Arial", 12, "bold")).pack(pady=5)
        self.email_entry = tk.Entry(frame, width=35)
        self.email_entry.pack(pady=5)

        # Contraseña y cuadro de texto "censurado"
        tk.Label(frame, text="Contraseña", font=("Arial", 12, "bold")).pack(pady=5)
        self.password_entry = tk.Entry(frame, width=35, show="*")
        self.password_entry.pack(pady=5)

        # Botones Registrar y Volver
        tk.Button(frame, text="Registrar", command=self.registrar, font=("Arial", 11, "bold")).pack(fill="x", padx=80, pady=10)
        tk.Button(frame, text="Volver", command=self.mostrar_login, font=("Arial", 11, "bold")).pack(fill="x", padx=80, pady=5)

    def registrar(self):
        """
        Registra los datos del usuario nuevo en la BBDD
        """
        try:

            # Creamos una instancia de Usuario con los datos proporcionados
            usuario = Usuario(self.nombre_entry.get(), self.password_entry.get(), self.email_entry.get())

            # Registramos el usuario en la BBDD y lo indicamos
            self.auth_service.registrar(usuario)
            messagebox.showinfo("Éxito", "Usuario registrado")

            # Mostramos la pantalla de login
            self.mostrar_login()

        except Exception as error:
            messagebox.showerror("Error", str(error))

    def mostrar_menu_principal(self):
        """
        Muestra el menú principal con los botones a las funciones asociadas
        """

        # Limpiamos la pantalla
        self.limpiar_pantalla()

        # Frame Principal
        frame = tk.Frame(self.root)
        frame.pack(expand=True, fill="x")

        # Creamos un mensaje de bienvenida con el nombre del usuario
        tk.Label(frame, text=f"Bienvenido/a {self.usuario_actual.nombre}", font=("Arial", 18, "bold")).pack(pady=25)

        # Creamos los botones para todas las funciones
        tk.Button(frame, text="Crear cuenta", command=self.crear_cuenta, font=("Arial", 11)).pack(fill="x", padx=220, pady=5)
        tk.Button(frame, text="Ver saldo", command=self.ver_saldo, font=("Arial", 11)).pack(fill="x", padx=220, pady=5)
        tk.Button(frame, text="Depositar", command=self.depositar, font=("Arial", 11)).pack(fill="x", padx=220, pady=5)
        tk.Button(frame, text="Retirar", command=self.retirar, font=("Arial", 11)).pack(fill="x", padx=220, pady=5)
        tk.Button(frame, text="Transferir", command=self.transferir, font=("Arial", 11)).pack(fill="x", padx=220, pady=5)
        tk.Button(frame, text="Historial", command=self.ver_historial, font=("Arial", 11)).pack(fill="x", padx=220, pady=5)
        tk.Button(frame, text="Notificaciones", command=self.ver_notificaciones, font=("Arial", 11)).pack(fill="x", padx=220, pady=5)
        tk.Button(frame, text="Cerrar sesión", command=self.cerrar_sesion, font=("Arial", 11)).pack(fill="x", padx=220, pady=20)

    def crear_cuenta(self):
        """
        Intenta crear una cuenta en la BBDD
        """
        ventana = tk.Toplevel(self.root)
        ventana.title("Crear cuenta")
        ventana.geometry("400x300")
        ventana.minsize(400, 300)

        # Hacemos que la subventana se comporte como principal para no perderla de vista
        ventana.transient(self.root)
        ventana.grab_set()
        ventana.focus_force()

        # Frame Principal
        frame = tk.Frame(ventana)
        frame.pack(expand=True, fill="both")

        # Título
        tk.Label(frame, text="Crear cuenta bancaria", font=("Arial", 18, "bold")).pack(pady=20)

        # Etiqueta
        tk.Label(frame, text="Selecciona el tipo de cuenta", font=("Arial", 12, "bold")).pack(pady=10)

        # Variable del selector
        tipo_var = tk.StringVar()
        tipo_var.set("ahorros") # Ponemos un valor por defecto

        # Opciones del selector
        opciones = ["ahorros", "corriente"]

        # Selector
        dropdown = tk.OptionMenu(frame, tipo_var, *opciones)
        dropdown.config(font=("Arial", 11), width=20)
        dropdown.pack(pady=10)

        def confirmar():
            """
            Función llamada por el botón de 'Crear cuenta' que recomila los datos seleccionados y crea la cuenta
            """
            try:
                cuenta = Cuenta(self.usuario_actual.id, tipo_var.get(), 0)

                self.cuenta_service.crear_cuenta(cuenta)

                messagebox.showinfo("OK", f"Cuenta {tipo_var.get()} creada.")
                ventana.destroy()
            except Exception as error:
                messagebox.showerror("Error", str(error))

        # Botones Crear cuenta y Volver
        tk.Button(frame, text="Crear cuenta", command=confirmar, font=("Arial", 11, "bold")).pack(fill="x", padx=80, pady=10)
        tk.Button(frame, text="Volver", command=ventana.destroy, font=("Arial", 11, "bold")).pack(fill="x", padx=80, pady=5)
    
    def ver_saldo(self):
        """
        Muestra el saldo de las cuentas del usuario
        """
        try:
            # Obtenemos las cuentas del usuario
            cuentas = self.cuenta_service.obtener_cuentas_usuario(self.usuario_actual.id)

            # Creamos un texto uniendo una cadena por cada cuenta y la mostramos con un mensaje emergente
            texto = "\n".join([f"Tipo de cuenta: {c.tipo} - Saldo: {c.saldo}€" for c in cuentas])
            messagebox.showinfo("Saldo", texto if texto else "Sin cuentas")

        except Exception as error:
            messagebox.showerror("Error", str(error))

    def depositar(self):
        """
        Permite depositar dinero en una cuenta
        """

        # Llamamos a la función para dar a elegir la cuenta sobre la que actuar
        cuenta = self.seleccionar_cuenta("Seleccionar cuenta para depósito")

        # Si no hay cuenta no hacemos nada
        if not cuenta:
            return
        
        # Creamos la ventana emergente con su título y tamaño mínimo
        ventana = tk.Toplevel(self.root)
        ventana.title("Depositar dinero")
        ventana.geometry("450x350")
        ventana.minsize(450,350)

        # Hacemos que la subventana se comporte como principal para no perderla de vista
        ventana.transient(self.root)
        ventana.grab_set()
        ventana.focus_force()

        # Frame principal
        frame = tk.Frame(ventana)
        frame.pack(expand=True, fill="both")
        
        # Etiquetas y cuadro para introducir el importe
        tk.Label(frame, text="Indica la cantidad de dinero", font=("Arial", 12, "bold")).pack(pady=10)
        tk.Label(frame, text="Monto", font=("Arial", 11)).pack(pady=10)
        monto_entry = tk.Entry(frame)
        monto_entry.pack()

        def confirmar():
            """
            Función que llama el botón Confirmar para relizar el depósito de dinero
            """
            try:
                # Convertirmos el dinero introducido en float
                try:
                    monto = round(float(monto_entry.get()), 2)   
                except ValueError:
                    messagebox.showerror("Error", "Formato no válido. Introduce la cantidad en números.")
                    return
                
                if monto <= 0:
                        messagebox.showerror("Error", "Introduce una cantidad válida.")
                        return

                # Llamamos al método depositar y le pasamos el id de la cuenta y el importe, mostrando un mensaje emergente
                self.transaccion_service.depositar(cuenta.id, monto = monto)
                messagebox.showinfo("OK", "Depósito realizado")
                ventana.destroy()

            except Exception as error:
                messagebox.showerror("Error", str(error))

        # Botones
        tk.Button(frame, text="Confirmar", command=confirmar, font=("Arial", 11, "bold")).pack(fill="x", padx=80, pady=10)
        tk.Button(frame, text="Volver", command=ventana.destroy, font=("Arial", 11, "bold")).pack(fill="x", padx=80, pady=5)

    def retirar(self):
        """
        Permite retirar dinero de una cuenta
        """

        # Almacenamos la cuenta seleccionada por el usuario
        cuenta = self.seleccionar_cuenta("Seleccionar cuenta para retirar dinero")
        if not cuenta:
            return
        
        # Creamos la subventana con su título y tamaño mínimo
        ventana = tk.Toplevel(self.root)
        ventana.title("Retirar dinero")
        ventana.geometry("450x350")
        ventana.minsize(450,350)

        # Hacemos que la subventana se comporte como principal para no perderla de vista
        ventana.transient(self.root)
        ventana.grab_set()
        ventana.focus_force()

        # Frame Principal
        frame = tk.Frame(ventana)
        frame.pack(expand=True, fill="both")

        # Etiquetas y cuadro de texto
        tk.Label(frame, text="Indica la cantidad de dinero", font=("Arial", 12, "bold")).pack(pady=10)
        tk.Label(frame, text="Monto", font=("Arial", 11)).pack(pady=10)
        monto_entry = tk.Entry(frame)
        monto_entry.pack()

        def confirmar():
            """
            Función llamada por el botón Confirmar para realizar el retiro de dinero
            """
            try:
                # Convertirmos el dinero introducido en float
                try:
                    monto = round(float(monto_entry.get()), 2)   
                except ValueError:
                    messagebox.showerror("Error", "Formato no válido. Introduce la cantidad en números.")
                    return
                
                if monto <= 0:
                    messagebox.showerror("Error", "Introduce una cantidad válida.")
                    return


                # Realiamos el retiro de dinero e informamos
                self.transaccion_service.retirar(cuenta.id, monto)
                messagebox.showinfo("OK", "Retiro realizado")
                ventana.destroy()

            except Exception as error:
                messagebox.showerror("Error", str(error))

        # Botones
        tk.Button(frame, text="Confirmar", command=confirmar, font=("Arial", 11, "bold")).pack(fill="x", padx=80, pady=10)
        tk.Button(frame, text="Volver", command=ventana.destroy, font=("Arial", 11, "bold")).pack(fill="x", padx=80, pady=5)

    def transferir(self):
        """
        Permite transferir dinero
        """

        # Almacenamos la cuenta seleccionada por el usuario como origen de la transferencia
        # Si no hay cuenta lo indicamos
        cuenta_origen = self.seleccionar_cuenta("Cuenta origen")
        if not cuenta_origen:
            return
        
        # Creamos la subventana con título y tamaño mínimo
        ventana = tk.Toplevel(self.root)
        ventana.title("Transferencias")
        ventana.geometry("450x350")
        ventana.minsize(450,350)

        # Hacemos que la subventana se comporte como principal para no perderla de vista
        ventana.transient(self.root)
        ventana.grab_set()
        ventana.focus_force()

        # Frame Principal
        frame = tk.Frame(ventana)
        frame.pack(expand=True, fill="both")

        # Etiquetas y cajas de texto
        tk.Label(frame, text="Cuenta destino (ID)", font=("Arial", 12, "bold")).pack(pady=10)
        destino_entry = tk.Entry(frame)
        destino_entry.pack()
        tk.Label(frame, text="Monto", font=("Arial", 12, "bold")).pack(pady=10)
        monto_entry = tk.Entry(frame)
        monto_entry.pack()

        def confirmar():
            try:
                # Almacenamos el id como integer introducido y el dinero como float
                destino_id = int(destino_entry.get())

                # Convertirmos el dinero introducido en float
                try:
                    monto = round(float(monto_entry.get()), 2)   
                except ValueError:
                    messagebox.showerror("Error", "Formato no válido. Introduce la cantidad en números.")
                    return

                if monto <= 0:
                    messagebox.showerror("Error", "Introduce una cantidad válida.")
                    return


                # Llamamos al método transferir y le pasamos los argumentos necesarios
                self.transaccion_service.transferir(cuenta_origen.id, destino_id, monto)

                # Mostramos un mensaje emergente
                messagebox.showinfo("OK", "Transferencia realizada")
                ventana.destroy()

            except Exception as error:
                messagebox.showerror("Error", str(error))

        # Botones
        tk.Button(frame, text="Confirmar", command=confirmar, font=("Arial", 11, "bold")).pack(fill="x", padx=80, pady=10)
        tk.Button(frame, text="Volver", command=ventana.destroy, font=("Arial", 11, "bold")).pack(fill="x", padx=80, pady=5)

    def ver_historial(self):
        """
        Permite obtener historial de transacciones de una cuenta
        """
        try:
            
            # Almacenamos la cuenta seleccionada por el usuario
            cuenta = self.seleccionar_cuenta("Seleccionar cuenta para ver su historial")
            if not cuenta:
                return
            
            # Obtenemos las transacciones de esa cuenta salientes y entrantes, y las unimos en 1 variable
            transacciones_salientes = self.transaccion_repo.obtener_por_cuenta(cuenta.id)
            transacciones_entrantes = self.transaccion_repo.obtener_recibidas(cuenta.id)
            transacciones = transacciones_salientes + transacciones_entrantes

            # Ordenamos todas las transacciones por fecha de forma descendente
            transacciones.sort(key=lambda transaccion: transaccion.fecha, reverse=True)
            
            # Si no hay transacciones lo indicamos con un mensaje emergente
            if not transacciones:
                messagebox.showinfo("Historial", "Sin movimientos")
                return

            # Creamos uns subventana con título y un campo de texto
            ventana = tk.Toplevel(self.root)
            ventana.title("Historial")
            text_widget = tk.Text(ventana, width=50, height=20)
            text_widget.pack()

            # Hacemos que la subventana se comporte como principal para no perderla de vista
            ventana.transient(self.root)
            ventana.grab_set()
            ventana.focus_force()

            # Colores
            # Creamos diferentes etiquetas de configuración para el color de la letra
            text_widget.tag_config("deposito", foreground="green")
            text_widget.tag_config("retiro", foreground="red")
            text_widget.tag_config("transferencia", foreground="blue")
            text_widget.tag_config("titulo", font=("Arial", 10, "bold"))

            # Recorremos las transacciones recogidas
            for transaccion in transacciones:

                # Almacenamos el tipo y lo ponemos en mayúsculas
                tipo = transaccion.tipo.upper()

                # Insertamos la fecha de la transacción con la etiqueta título para que tenga un formato más visible
                text_widget.insert(tk.END, f"[{transaccion.fecha}]\n", "titulo")

                # Dependiendo del tipo de transacción lo mostramos diferente (signo y color)
                if tipo == "DEPOSITO":
                    text_widget.insert(tk.END, f"Tipo: DEPÓSITO\nMonto: + {transaccion.monto}€\n", "deposito")
                elif tipo == "RETIRO":
                    text_widget.insert(tk.END, f"Tipo: RETIRO\nMonto: - {transaccion.monto}€\n", "retiro")
                else:

                    # Dependiendo de si la transferencia es saliente o entrante, mostraremos el id de destino y un valor "+" o "-"
                    if tipo == "TRANSFERENCIA":
                        if transaccion.destinatario_id == cuenta.id:
                            texto_tipo = "TRANSFERENCIA RECIBIDA"
                        else:
                            texto_tipo = "TRANSFERENCIA ENVIADA"
                    text_widget.insert(tk.END, f"Tipo: {texto_tipo}\nMonto: {"+" if texto_tipo == "TRANSFERENCIA RECIBIDA" else "-"}{transaccion.monto}€\n", "transferencia")
            
                text_widget.insert(tk.END, f"Descripción: {transaccion.descripcion or '---'}\n")
                
                # Si la transacción es una transferencia indicamos el id de la cuenta destinataria
                if tipo == "TRANSFERENCIA" and transaccion.destinatario_id != cuenta.id:
                    text_widget.insert(tk.END, f"Destino: {transaccion.destinatario_id}\n", "transferencia")

                # Añadimos una línea al final para diferencias las distintas transacciones de una forma más visual
                text_widget.insert(tk.END, "-" * 30 + "\n\n")
            
            # Deshabilitamos el cuadro de texto para que el usuario no pueda editarlo
            text_widget.config(state="disabled")

        except Exception as error:
            messagebox.showerror("Error", str(error))

    def ver_notificaciones(self):
        """
        Permite ver las notificaciones
        """
        try:

            # Almacena las notificaciones del usuario actual o una lista vacía
            notificaciones = self.notificacion_service.obtener_notificaciones_usuario(self.usuario_actual.id) or []

            # Si no hay notificaciones se indica con un mensaje emergente
            if not notificaciones:
                messagebox.showinfo("Notificaciones", "No tienes notificaciones")
                return
            
            # Almacemos el texto a mostrar
            texto = ""

            # Recorremos las notificaciones
            for notificacion in notificaciones:

                # Las marcamos como enviadas porque ya se las hemos mostrado al usuario
                self.notificacion_service.marcar_como_enviada(notificacion.id)

                # Almacenamos la información
                texto += (
                    f"[{notificacion.fecha}]\n"
                    f"{notificacion.mensaje}\n"
                    f"Estado: {notificacion.estado}\n"
                    f"{'-'*25}\n"
                )

            # Creamos una subventana con su título
            ventana = tk.Toplevel(self.root)
            ventana.title("Notificaciones")

            # Hacemos que la subventana se comporte como principal para no perderla de vista
            ventana.transient(self.root)
            ventana.grab_set()
            ventana.focus_force()

            # Creamos un campo de texto e insertamos el texto de las notificaciones, deshabilitando la escritura del cuadro de texto
            text_widget = tk.Text(ventana, width=50, height=20)
            text_widget.pack()
            text_widget.insert(tk.END, texto)
            text_widget.config(state="disabled")
          
        except Exception as error:
            messagebox.showerror("Error", str(error))

    def seleccionar_cuenta(self, titulo="Seleccionar cuenta"):
        """
        Función que muestra al usuario un listado de sus cuentas para poder realizar operaciones sobre ella
        """

        # Creamos una subventana con el título proporcionado o el que indicamos por defecto
        # con su tamaño mínimo predeterminado
        ventana = tk.Toplevel(self.root)
        ventana.title(titulo)
        ventana.geometry("450x350")
        ventana.minsize(450,350)

        # Hacemos que la subventana se comporte como principal para no perderla de vista
        ventana.transient(self.root)
        ventana.grab_set()
        ventana.focus_force()

        # Frame principal
        frame = tk.Frame(ventana)
        frame.pack(expand=True, fill="both")

        # Obtenemos las cuentas del usuario actual
        cuentas = self.cuenta_service.obtener_cuentas_usuario(self.usuario_actual.id)

        # Si no hay cuentas lo indicamos y volvemos al menú principal
        if not cuentas:
            messagebox.showerror("Error", "No tienes cuentas")
            ventana.destroy()
            return None
        
        # Título
        tk.Label(frame, text="Seleccione una cuenta", font=("Arial", 18, "bold")).pack(pady=20)

        # Almacenamos las cuentas como opciones
        opciones = [f"ID {i+1} - {c.tipo} - Saldo: {c.saldo}" for i, c in enumerate(cuentas)]

        # Variable del selector
        cuenta_var = tk.StringVar()
        cuenta_var.set(opciones[0]) # Por defecto seleccionamos la primera cuenta

        # Selector
        dropdown = tk.OptionMenu(frame, cuenta_var, *opciones)
        dropdown.config(font=("Arial", 11), width=35)
        dropdown.pack(pady=15)

        # Almacenamos un diccionario con los datos del cuenta
        resultado = {"cuenta": None}

        def confirmar():
            """
            Función que llama el botón Aceptar para almacenar el índice de la cuenta seleccionada
            """
            index = opciones.index(cuenta_var.get())

            resultado["cuenta"] = cuentas[index]
            ventana.destroy()

        # Botones
        tk.Button(frame, text="Aceptar", command=confirmar, font=("Arial", 11, "bold")).pack(fill="x", padx=80, pady=10)
        tk.Button(frame, text="Volver", command=ventana.destroy, font=("Arial", 11, "bold")).pack(fill="x", padx=80, pady=5)
        
        # Esperamos que se realicen las operaciones
        self.root.wait_window(ventana)

        # Devolvemos la cuenta seleccionada
        return resultado["cuenta"]

    def cerrar_sesion(self):
        """
        Cierra la sesión actual borrando de "memoria" el último usuario logueado y actualizamos el último acceso
        """

        # Si existe un usuario almacenado
        if self.usuario_actual:

            # Lanzamos confirmación al usuario
            # Si indica que sí, actualizamos el último acceso, limpiamos la información del usuario actual y mostramos la pntalla de login
            if messagebox.askyesno("Confirmar", "¿Cerrar sesión?"):
                self.usuario_repo.actualizar_ultimo_acceso(self.usuario_actual.id)
                self.usuario_actual = None
                self.mostrar_login()

    def limpiar_pantalla(self):
        """
        Limpia la pantalla
        """
        for widget in self.root.winfo_children():
            widget.destroy()