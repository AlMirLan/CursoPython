# Mirabent Landero, Alejandro
# Ejercicio 4.1: En una determinada empresa, sus empleados son evaluados al final de cada año. Los puntos que pueden obtener en la evaluación comienzan en 0.0 y pueden ir
# aumentando. Los puntos que puedan conseguir los empleados se categorizan en 3 niveles, como indica la siguiente tabla.
# Nivel Puntuación
# Inaceptable 0.0
# Aceptable 0.4
# Meritorio 0.6 o más
# La cantidad de dinero conseguida en cada nivel es de 2400€ multiplicada por la puntuación del nivel.
# Escribir un programa que lea la puntuación del usuario e indique su nivel de rendimiento, así como la cantidad de dinero que recibirá el usuario.

# Solicitamos la puntuación al usuario
puntuacion = float(input("Introduce la puntuación: "))
resultado = ""
importe_base = 2400
dinero = 0

# Se comprueba la puntuación introducida
# Si la puntuación introducida es menor a 0.4
if puntuacion < 0.4:

    # El resultado es Inaceptable
    resultado = "Inaceptable"

# Si la puntuación es menor a 0.6
elif puntuacion < 0.6:

    # El resultado es Aceptable
    resultado = "Aceptable"

    # Calculamos el importe multiplicando el importe base "2400" por "0.4"
    dinero = importe_base * 0.4

# Si la puntuación es cualquier otra
else:

    # El resultado es Meritorio
    resultado = "Meritorio"
    
    # Calculamos el importe multiplicando el importe base "2400" por "0.6"
    dinero = importe_base * 0.6

# Se muestra por pantalla el resultado
# Ponemos los {} donde pasaremos luego los parámetros
print("Con una puntuación de {} : {}, obtienes una cantidad de {}€.".format(puntuacion, resultado, dinero))