# Mirabent Landero, Alejandro
# Ejercicio 3.8: Escribir un programa que pregunte al usuario su nombre, edad, dirección y teléfono y lo guarde en un diccionario.
# Después debe mostrar por pantalla el mensaje:
# <nombre> tiene <edad> años, vive en <dirección> y su número de teléfono es <teléfono>.

# Creamos un diccionario vacío
diccionario = {}

# Solicitamos los datos y así se van añadiendo la clave y valor
diccionario['nombre'] = input("Introduce tu nombre: ")
diccionario['edad'] = input("Introduce tu edad: ")
diccionario['direccion'] = input("Introduce tu dirección: ")
diccionario['telefono'] = input("Introduce tu telefono: ")

# Mostramos por pantalla el mensaje
print(f"{diccionario['nombre']} tiene {diccionario['edad']} años, vive en {diccionario['direccion']} y su número de teléfono es {diccionario['telefono']}")


