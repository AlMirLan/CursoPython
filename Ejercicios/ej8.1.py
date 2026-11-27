# Mirabent Landero, Alejandro
# Ejercicio 8.1: vamos a crear dos clases para simular la operación de un banco que tiene 3 clientes La estructura de clases es la siguiente:
# Cliente
#   atributos
#       nombre
#       cash # cantidad de dinero que tiene en el banco
#   métodos
#       __init
#       ingresar
#       extraer
#       consultar_cash # devuelve la cantidad de dinero de que dispone en el banco
#       imprimir_cash # imprime por pantalla el dinero que el cliente tiene en el banco
# Banco
#   atributos
#       3 # clientes 3 objetos de la clase Cliente)
#   métodos
#       __init
#       operar # simulará operaciones de los clientes ingresos y extracciones de dinero
#       cash_total # imprimirá para cada usuario la cantidad de dinero que tiene en el banco y el total del dinero que dispone el banco
#
# El programa principal creará el objeto banco, llamará a operar y llamará a cash_total

# Clase Cliente
class Cliente:

    def __init__(self, nombre, cash):
        self.nombre = nombre
        self.cash = cash

    def consultar_cash(self):
        return self.cash
    
    def ingresar(self, cantidad):
        self.cash += cantidad
        print(f"\33[32m{self.nombre} ha ingresado la cantidad de {cantidad}€. Nuevo saldo -> {self.consultar_cash()}€\33[0m")
    
    def extraer(self, cantidad):
        if self.consultar_cash() < cantidad:
            print(f"\33[31mSaldo -> {self.consultar_cash()}€. No puedes extraer {cantidad}€\33[0m")
        else:
            self.cash -= cantidad
            print(f"\33[31m{self.nombre} ha extraído la cantidad de {cantidad}€. Nuevo saldo -> {self.consultar_cash()}€\33[0m")
        
    def imprimir_cash(self):
        return f"{self.consultar_cash()}€"

    def __str__(self):
        return f"\33[33mCliente: {self.nombre} -- Saldo: {self.imprimir_cash()}\33[0m"


# Clase Banco
class Banco:

    def __init__(self, cliente1, cliente2, cliente3):
        self.cliente1 = Cliente(cliente1.nombre, cliente1.cash)
        self.cliente2 = Cliente(cliente2.nombre, cliente2.cash)
        self.cliente3 = Cliente(cliente3.nombre, cliente3.cash)

    def operar(self):
        self.cliente1.ingresar(10)
        self.cliente2.ingresar(23)
        self.cliente3.ingresar(2345)
        self.cliente1.extraer(25)
        self.cliente2.extraer(10)
        self.cliente2.extraer(155)

    def cash_total(self):
        print("\nLista de clientes y su saldo:")
        print(self.cliente1)
        print(self.cliente2)
        print(self.cliente3)
        print(f"\nSaldo total en el banco: {self.cliente1.consultar_cash() + self.cliente2.consultar_cash() + self.cliente3.consultar_cash()}\n")

# Creamos los clientes
cliente1 = Cliente("Alejandro", 230)
cliente2 = Cliente("Manoli", 536)
cliente3 = Cliente("María", 15)

# Creamos un banco y le pasamos los clientes
banco1 = Banco(cliente1, cliente2, cliente3)

# Realizamos las operaciones
print("Datos antes de operar:")
banco1.cash_total()
banco1.operar()
print("\nDatos después de operar:")
banco1.cash_total()
