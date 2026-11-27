# Ejercicio 3.8: Escribir un programa que pregunte al usuario su nombre, edad, dirección y teléfono y lo guarde en un diccionario.
# Después debe mostrar por pantalla el mensaje:
# <nombre> tiene <edad> años, vive en <dirección> y su número de teléfono es <teléfono>.

# SOLUCIÓN ENRIQUE
# Entrada
nombre = input("¿Cómo te llamas?\n")
edad = input("¿Cuántos años tienes?\n")
direccion = input("¿Cuál es tu dirección?\n")
telefono = input("¿Cuál es tu número de teléfono?\n")

# Definimos el diccionario asociando todos los valores de entrada como "values"
datos_usuario = {
    'nombre': nombre,
    'edad': edad,
    'direccion': direccion,
    'telefono': telefono
}

# Salida
plantilla = "{nombre} tiene {edad} años, vive en {direccion} y su número de teléfono es {telefono}."

print(plantilla.format(**datos_usuario))

# """print(plantilla.format(
#     nombre=datos_usuario['nombre'], 
#     edad=datos_usuario['edad'], 
#     direccion=datos_usuario['direccion'], 
#     telefono=datos_usuario['telefono']
# ))"""
