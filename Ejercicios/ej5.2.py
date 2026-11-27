# Mirabent Landero, Alejandro
# Ejercicio 5.2: Escribir una función que calcule el total de una factura tras aplicarle el IVA
# La función debe recibir la cantidad sin IVA y el porcentaje de IVA a aplicar, y devolver el total de la factura.
# Si se invoca la función sin pasarle el porcentaje de IVA, deberá aplicar un 21%
# El precio sin IVA y el IVA a aplicar se solicitarán al usuario.

# Solicitud de datos
def solicitar_datos():
    """
    Solicita al usuario el precio sin IVA y el IVA a aplicar en la factura
    """
    # No se realiza ninguna comprobación ya que para evitar que el programa se "rompiese" tendría que usar try... para evitar que el usuario no introduzca un dato no válido
    precio_sin_iva = float(input("Introduzca el precio de la factura sin IVA: "))
    iva = input("Introduzca el IVA a aplicar: ")

    return precio_sin_iva, iva


# Calcular importe total de la factura
def calcular_factura(precio, iva = 21):
    """
    Recibe un importe e iva, siendo 21 en caso de no recibirlo, y devuelve el total de la factura
    """
    print(f"El total de la factura con un importe de {precio}€ aplicándole el {iva}% de IVA es -> {precio + (precio * iva / 100)}€")

# Llamamos a la función
# Solicitamos los datos y los almacenamos en 2 variables
precio, iva = solicitar_datos()

# Si el iva está vacío
if iva == "":

    # Llamamos a la función pasándole solo el precio como argumento
    calcular_factura(precio)

# Sino
else:

    # Le pasamos el precio y convertimos el iva a float para poder operar con él
    calcular_factura(precio, int(iva))