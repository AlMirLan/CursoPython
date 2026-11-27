# # Mirabent Landero, Alejandro
# Ejercicio 8.2: vamos a practicar con la definición de clases, herencia y polimorfismo
# Crearemos una clase base llamada Dispositivo que contenga dos atributos marca y modelo Y dos métodos
# - encender() imprime un texto por pantalla "Encendiendo el dispositivo
# - info devuelve un string que indique la marca y el modelo
# Podéis crear alguna otra variable que consideréis útil
# A partir de la clase Dispositivo crearéis tres clases hijas
# 1. Smarthphone tendrá un atributo adicional sistema_operativo y sobre escribirá el método encender() para imprimir por pantalla un texto personalizado,
# indicando el sistema operativo o algún otro atributo que consideréis útil
# 2. Smartwatch tendrá un atributo adicional water_resistant y sobre escribirá el método encender() para imprimir por pantalla un texto personalizado, los
# atributos que aporten información
# 3. CamaraDigital tendrá un atributo adicional (pensar en atributos reales de una cámara), y sobre escribirá el método encender() para imprimir dos frases
#   • Imprimir "Encendiendo dispositivo ……""(método info de la clase Dispositivo)
#   • Imprimir un texto personalizado diferente al resto de clases, con los atributos que aporten información
# El programa principal deberá:
# - Crear instancias a las 3 clases hijas
# - Probar sus métodos y acceder a alguna variable de instancia

# Clase padre
class Dispositivo:

    # Constructor que recibe 2 parámetros
    def __init__(self, marca, modelo):
        self.__marca = marca
        self.__modelo = modelo

    # Getters y Setters
    def get_marca(self):
        return self.__marca
    def set_marca(self, nueva_marca):
        self.__marca = nueva_marca
    def get_modelo(self):
        return self.__modelo
    def set_modelo(self, nuevo_modelo):
        self.__modelo = nuevo_modelo
    
    # Mostramos un mensaje
    def encender(self):
        print ("Encendiendo el dispositivo...")


    def info(self):
        return f"\33[32mMarca: {self.get_marca()} -- Modelo: {self.get_modelo()}\33[0m"
    
class Smartphone(Dispositivo):
    def __init__(self, marca, modelo, sistema_operativo):
        super().__init__(marca, modelo)
        self.__sistema_operativo = sistema_operativo

    def get_sistema_operativo(self):
        return self.__sistema_operativo
    def set_sistema_operativo(self, nuevo_sistema_operativo):
        self.__sistema_operativo = nuevo_sistema_operativo

    def encender(self):
        print(f"Encendiendo el dispositivo... Dispositivo {self.get_sistema_operativo()}")

    def info(self):
        return f"{super().info()} \33[33m-- Sistema Operativo: {self.get_sistema_operativo()}\33[0m"

class Smartwatch(Dispositivo):
    def __init__(self, marca, modelo, water_resistant = "IP67"):
        super().__init__(marca, modelo)
        self.__water_resistant = water_resistant

    def get_water_resistant(self):
        return self.__water_resistant
    def set_water_resistant(self, nuevo_water_resistant):
        self.__water_resistant = nuevo_water_resistant

    def encender(self):
        print(f"Encendiendo el dispositivo... Dispositivo con certificación {self.get_water_resistant()} al agua.")

    def info(self):
        return f"{super().info()} \33[33m--  Resistencia al agua {self.get_water_resistant()}\33[0m"

class CamaraDigital(Dispositivo):

    def __init__(self, marca, modelo, calidad):
        super().__init__(marca, modelo)
        self.__calidad = calidad

    def get_calidad(self):
        return self.__calidad
    def set_calidad(self, nueva_calidad):
        self.__calidad = nueva_calidad

    def encender(self):
        print(f"Encendiendo el dispositivo...Calidad seleccionada por defecto {self.get_calidad()} megapíxeles.")

    def info(self):
        segundo_print = f"\n\33[33mCalidad: {self.get_calidad()} megapíxeles.\33[0m"
        return super().info() + segundo_print
    
smartphone1 = Smartphone("Apple", "Iphone 13 Pro", "IOS")
smartwatch1 = Smartwatch("Xiaomi", "Watch 5", "IP68")
camaradigital1 = CamaraDigital("Sony", "ILCE6100", 24.2)

print("\33[31mSMARTPHONE:\33[0m")
smartphone1.encender()
print(smartphone1.info())
print(f"Sistema operativo: {smartphone1.get_sistema_operativo()}")

print("\n\33[31mSMARTWATCH:\33[0m")
smartwatch1.encender()
print(smartwatch1.info())
print(f"Tiene una resistencia al agua de {smartwatch1.get_water_resistant()}")

print("\n\33[31mCAMARA DIGITAL:\33[0m")
camaradigital1.encender()
print(camaradigital1.info())
print(f"Modelo: {camaradigital1.get_modelo()}")

print()


# SOLUCIÓN PATRICIA LÓPEZ
####  EJERCICIO 8.2    ######

# class Dispositivo:
    
#     def __init__(self, marca, modelo):
#         self.marca = marca         # Variables de instancia (únicas por objeto)
#         self.modelo = modelo

#     def __str__(self):
#         return f"Dispositivo {self.marca} modelo {self.modelo}"

#     def encender(self):
#         print("Encendiendo dispositivo...")

#     def info(self):
#         print(self)

# class Smartphone(Dispositivo): 

#     def __init__(self, marca, modelo, so):
#         super().__init__(marca, modelo)
#         self.sistema_operativo=so

#     def encender(self):
#         print(f"Encendiendo dispositivo {self.marca} modelo {self.modelo}")


# class Smartwatch(Dispositivo): 
       
#     def __init__(self, marca, modelo, wr=True):
#         super().__init__(marca, modelo)
#         self.water_resistant=wr

#     def encender(self):
#         print(f"Encendiendo smartwatch {self.marca} modelo {self.modelo} y resistente al agua = {"Sí" if self.water_resistant else "No"}")


# class CamaraDigital(Dispositivo):
    
#     def __init__(self, marca, modelo, mpx):
#         super().__init__(marca, modelo)
#         self.megapixel=mpx

#     def encender(self):
#         Dispositivo.encender()
#         print(f"Encendiendo dispositivo {self.marca} modelo {self.modelo} y resistente al agua = {self.megapixel}")



# print("\nSMARTPHONE")
# smart=Smartphone("Samsung", "Galaxy S25","Android")
# smart.encender()
# smart.info()

# print("\nSMARTWATCH")
# watch=Smartwatch("Samsung", "Galaxy Watch7")
# watch.encender()
# watch.info()

# print("\nCÁMARA DIGITAL")
# camara=CamaraDigital("Canon","EOS R100",25.8)
# camara.encender()
# camara.info()