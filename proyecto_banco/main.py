from gui import BancoApp
from database import inicializar_db

# Archivo principal del programa
if __name__ == "__main__":

    # Creamos la BBDD y tablas
    inicializar_db()

    # Ejecutamos el programa
    app = BancoApp()
    app.run()