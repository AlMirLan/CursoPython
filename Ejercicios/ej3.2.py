# Mirabent Landero, Alejandro
# Ejercicio 3.2: Escribir un programa que:
#   - Pregunte por consola por los productos de una cesta de la compra, separados por comas.
#   - Muestre por pantalla cada uno de los productos en una línea distinta.

entrada = input("Introduce los productos, separados por comas: ")

lista_productos = entrada.split(",")

print(lista_productos)

for item in lista_productos:
    print(item)