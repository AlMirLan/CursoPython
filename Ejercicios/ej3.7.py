# Mirabent Landero, Alejandro
# Ejercicio 3.7: Escribir un programa que:
#   - Almacene el abecedario en una lista
#   - A partir de la anterior, obtenga otra lista donde se hayan eliminado las letras que ocupen posiciones múltiplos de 3
#   - Muestre por pantalla la lista resultante
abecedario = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'ñ', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

# Copiamos la lista
abecedario_recortado = abecedario.copy()

# Borramos desde la primera posición múltiplo de 3 (siendo 'c' la primera en borrarse) al final, avanzando de 3 en 3
del abecedario_recortado[2::3]

# Mostramos por pantalla el abecedario recortado
print(f"Abecedario recortado -> {abecedario_recortado}")

# abecedario = list("abcdefghijklmnñopqrstuvwxyz")
# del abecedario[2::3]