# Mirabent Landero, Alejandro
# Ejercicio 3.1:
# Escribir un programa que haga lo siguiente:
# Pregunte el nombre completo del usuario en la consola
# Muestre por pantalla el nombre completo del usuario tres veces:
#   - Una con el texto como lo ha entrado el usuario
#   - Otra con todas las letras minúsculas
#   - Otra con todas las letras mayúsculas

nombre_completo = input("Introduce tu nombre completo: ")
print("Nombre introducido: ", nombre_completo)
print("En minúsculas: ", nombre_completo.lower())
print("En mayúsculas: ", nombre_completo.upper())