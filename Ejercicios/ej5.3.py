# Mirabent Landero, Alejandro
# Ejercicio 5.3: Escribir dos funciones que realicen los siguiente:
#   - La primera función debe calcular el área de un círculo
#   - La segunda debe calcular el volumen de un cilindro, usando la primera función.
# Área del círculo = PI * radio ^ 2
# Volumen del cilindro = Área del círculo * Altura

# Importamos math para poder usar PI
import math

# Función que solicita los datos y devuelve una tupla con ellos
def solicitar_datos():
    """
    Solicita al usuario radio de un círculo y la altura del cilindro que se haría con él para calcular área y volumen respectivamente
    """
    radio = float(input("Introduce el radio del círculo en cm: "))
    altura = float(input("Introduce la altura en cm del cilindro que quieres construir con el círculo anterior: "))

    return radio, altura

# Función que recibe el radio como argumento y devuelve el área
def calcular_area(radio):
    """
    Recibe el radio de un círculo y devuelve su área.
    """
    return math.pi * (radio**2)

# Función que recibe el radio y altura, y devuelve el volumen
def calcular_volumen(radio, altura):
    """
    Recibe radio y altura, y devuelve el volumen
    """

    return calcular_area(radio) * altura

# Solicitamos los datos
radio, altura = solicitar_datos()

# Llamamos a las funciones
print(f"El área del círculo cuyo radio es {radio}cm -> {calcular_area(radio):.2f}cm²")
print(f"El volumen del cilindro cuyo radio es {radio}cm y su altura es {altura}cm -> {calcular_volumen(radio, altura):.2f}cm³")

