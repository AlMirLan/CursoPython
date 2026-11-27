# Mirabent Landero, Alejandro
# Ejercicio 3.6: Escribir un programa que:
#   - Pregunte al usuario los números ganadores de la lotería primitiva, separdos por espacios y desordenados
#   - Los almacene en una lista
#   - Los muestre por pantalla ordenados de menor a mayor (puedes utilizar el método join() del objeto list)

# Pedimos al usuario los datos
entrada = input("Introduce los números ganadores de la lotería separados por espacios y desordenados: ")

# Almacenamos los números introducidos como una lista
lista_numeros = entrada.split()

# Ordenamos la lista
lista_numeros.sort()

# Mostramos por pantalla
print(f"La lista de números ordenada -> {" - ".join(lista_numeros)}")

# Ordena los números siempre y cuando sean de 1 cifra. Si son de 2 cifras entonces ya no ordena
# correctamente. Habría que usar alguna estructura más avanzada como un map, for, etc.