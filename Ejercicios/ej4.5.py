# Mirabent Landero, Alejandro
# Ejercicio 4.5: Crea un buscador simple que buscando el equipo nos dé por resultado:
# "El equipo [nombre] es de la región [region], y obtuvo [victorias] victorias y [derrotas] derrotas en el mundial
# de League Of Legends de 2024"
# El equipo a buscar deberá solicitarse al usuario. En caso de no existir, deberá mostrar un mensaje indicándolo

# Creamos el dicionario. Como clave tenenemos el nombre del equipo, y como valor otro diccionario con los datos de cada u no
equipos = {'TI': {'region':'Corea', 'victorias':6, 'derrotas':2}, 
           'G2 Esports': {'region':'Europa', 'victorias':4, 'derrotas':4}, 
           'JD Gaming': {'region':'China', 'victorias':5, 'derrotas':3}, 
           'Cloud9': {'region':'Norteamérica', 'victorias':3, 'derrotas':5}}

# Creamos la variable donde se almacerá los datos introducidos por el usuario
entrada = ""

# Creamos una plantilla para pasarle luego los parámetros
plantilla = "\nEl equipo {equipo} es de la región {region}, y obtuvo {victorias} victorias y {derrotas} derrotas en el mundial de League Of Legends de 2024."

# Mientras que el usuario no indique el fin introduciendo el "0"
while entrada != "0":

    # Pedimos al usuario que introduzca el nombre del equipo y le indicamos que con el "0" puede finalizar la búsqueda
    # Pasamos el dato introducido a minúsculas
    entrada = input("\nIntroduce el equipo a buscar, para salir escribe '0': ").lower()

    # Creamos una variable para controlar si se ha encontrado el equipo buscado
    encontrado = False

    # Recorremos una lista de las claves de los equipos
    for equipo in equipos.keys():

        # Si el equipo introducido es igual al equipo actual del bucle, en minúsculas
        if entrada == equipo.lower():

            # Marcamos que se ha encontrado
            encontrado = True

            # Mostramos por pantalla el resultado de la búsqueda
            print(plantilla.format(equipo = equipo, **equipos[equipo]))

            # Salimos del bucle
            break
    
    # Si el bucle termina ya sea por el break o por recorrer todo el diccionario y no se ha encontrado al equipo buscado
    if not encontrado:
     
     # Indicamos por pantalla que no se ha encontrado al equipo introducido
     print(f"\nEl equipo '{entrada}' no está en la base de datos.")

# Si el usuario introduce "0"
else:

    # Indicamos que la búsqueda ha terminado
    print("\n¡Búsqueda terminada!")