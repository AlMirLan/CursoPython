# Mirabent Landero, Alejandro
# Ejercicio 92: Realizar un programa en el que se solicitará al usuario que entre
# el nombre de un equipo de LoL y deberá consultar sus datos en un fichero json.
# -Solicitar el nombre del equipo al usuario
# -Cargar el archivo json y extraer sus resultados para consultarlos
# -Mostrar la respuesta
# "El equipo [ es de la región region y obtuvo [ victorias y [
# derrotas en el Mundial de League of Legends 2024 Sus jugadores son: [jugadores]""

import json

try:
    with open("equipos.json", "r") as file:
        datos_equipos = json.load(file)
except FileNotFoundError:
    print("Fichero no encontrado.")
except Exception as error:
    print(f"Otro error: {repr(error)}")

else:
    # Pedimos al usuario que introduzca el nombre del equipo
    entrada = input("Introduce el nombre del equipo a consultar: ")

    # Controlamos si hemos encontrado el equipo para indicarlo
    encontrado = False

    # Recorremos los datos del diccionario
    for equipo in datos_equipos:

        # Si encotramos el nombre
        if entrada.lower() == equipo['nombre'].lower():

            # Marcamos que lo hemos encontrado
            encontrado = True

            # Mostramos por pantalla el mensaje solicitado
            print(f"El equipo {equipo['nombre']} es de la región de {equipo['region']}, y obtuvo {equipo['victorias']} victorias y {equipo['derrotas']} derrotas en el Mundial de League of Legends 2024. Sus jugadores son: {", ".join(equipo['jugadores'])}.")

    # Si no lo hemos encontrado, lo indicamos por pantalla
    else:
        if not encontrado:
            print("Ese equipo no está en la base de datos.")