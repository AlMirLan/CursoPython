# Mirabent Landero, Alejandro
# Ejercicio 4.3: Escriba un programa que simule una hucha. El programa solcitará primero una cantidad, que será la cantidad de dinero que queremos ahorrar.
# A continuación, el programa solicitará una y otra vez la entrada de cantidades que se irán ahorrando, hasta que el total ahorrado iguale o supere al objetivo.

# Creamos donde almacenar la cantidad total ahorrada
hucha = 0

# Solicitamos al usuario el objetivo a alcanzar
objetivo = float(input("¿Cuánto dinero quiere ahorrar?: "))

# Mostramos por pantalla el dato introducido
print(f"Objetivo de ahorro: {objetivo}€.\n")

# Haremos iteraciones mientra lo acumulado no supere o iguale el objetivo proporcionado
while hucha < objetivo:

    # Le pedimos al usuario que introduzca cuando dinero ahorra
    cantidad = float(input("¿Cuánto dinero metes en la hucha?: "))

    # Lo sumamos en nuestro almacén/hucha
    hucha += cantidad

    # Mostramos por pantalla cuanto ha introducido, y cuanto lleva en total respecto al objetivo
    print(f"Has introducido {cantidad}€ en la hucha.\nHas ahorrado {hucha}€ de {objetivo}€.")
else:

    # Una vez alcanzado o superado el objetivo, mostramos como ha quedado
    print(f"¡Estupendo! Tu objetivo era ahorrar {objetivo}€ y has conseguido ahorrar {hucha}€.")

# Cuando se introducen los datos se deberían hacer comprobaciones por si introduce un dato no válido como letras, etc. Pero para eso
# habría que controlar con un try lo que se introduce, etc y todavía no lo hemos dado.