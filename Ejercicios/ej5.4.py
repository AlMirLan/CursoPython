# Mirabent Landero, Alejandro
# Ejercicio 5.4: Crea una función "calcularMaxMin" que recibe una lista con valores numéricos y devuelve el valor
# máximo y el mínimo.
# Crea un programa que pida números por teclado y muestre el máximo y el mínimo (de todos los anteriores y el número entrado), utilizando la función anterior.
def calcularMaxMin(lista):
    """
    Recibe una lista de números y devuelve el máximo y mínimo de ella.
    """
    return max(lista), min(lista)

# Creamos una lista vacía para almacenar todos los números que introduzca el usuario
numeros = []

while True:
    entrada = input("Introduce un número para procesar o escribe 'salir' para terminar: ")
    
    if entrada.lower() == 'salir':
        break
    
    numero = float(entrada)
    numeros.append(numero)
    
    maximo, minimo = calcularMaxMin(numeros)
    
    print(f"Máximo actual: {maximo}")
    print(f"Mínimo actual: {minimo}")