# Mirabent Landero, Alejandro
# Ejercicio 5.1: Escriba un programa en Python que haga lo siguiente:
#   - Imprima todos los números primos entre 2 y 100
#   - Imprima cuántos números primos hay en total
# NOTA: Utiliza una función para comprobar si un número dado es primo o no

# Definimos una función para comprobar si el número que se le proporciona es primo
def is_primo(num):
    """
    Recibe como argumento un número y comprueba si es primo devolviendo True o False
    """
    # Recorremos un rango de 2 al número solicitado, esto sería desde el número 2 a 1 menos del número indicado
    for numero in range(2, num):
        
        # Si el número solicitado es divisible (con resto 0) entre el número de la iteración
        if num % numero == 0:

            # Devolvemos False porque no es primo, y se saldría del bucle
            return False
        
    # Si no hemos encontrado un número divisible, entonces es primo
    return True

# Definimos una función que recibe un número hasta el cual queremos comprobar todos los primos que hay
def print_numeros_primos(maximo):
    """
    Recibe un n máximo y comprueba desde el 2 a n todos los números para identificar los primos
    """
    # Mostramos un mensaje por pantalla
    print(f"Listado de números primos desde 2 hasta el {maximo}:")

    # Creamos un contador para almacenar la cantidad de números primos que identificamos
    contador = 0

    # Recorremos un rango desde 2 al número introducido +1
    for numero in range(2, maximo + 1):

        # Si la función para comprobar si es primo, nos devuelve True
        if is_primo(numero):

            # Aumentamos el contador
            contador += 1

            # Mostramos por pantalla el número identificado
            print(f"{numero}", end=" ")

    # Mostramos la cantidad de números primos que hemos encontrado
    print(f"\nCantidad de números primos -> {contador}")

# Llamamos a la función, pasándole el número máximo que queremos comprobar
print_numeros_primos(100)