# Mirabent Landero, Alejandro
# Ejercicio 4.6: Escriba un programa que imprima por pantalla este patrón:

# Recorremos el bucle las veces que queramos
for fila in range(12):

    # Si fila tiene valor impar
    if fila % 2 != 0:

        # Añadimos un espacio al comienzo
        print(" ", end="")
    
    # Ahora recorremos el bucle 2 veces si fila tiene un valor impar o 3 si tiene valor par, para imprimir 2 o 3 asteriscos
    for columna in range(2 if fila % 2 != 0 else 3):

        # Imprimimos un asterisco y luego un espacio
        print("*", end = " ")

    # Imprimimos un salto de línea
    print()    