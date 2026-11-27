# Mirabent Landero, Alejandro
# Ejercicio 4.4: Crea un diccionario de los 4 primeros equipos de League Of Legends que contenga: Nombre, región, victorias, derrotas, y haz que aparezcan
# en pantalla ordenados por victorias.

# Creamos el dicionario. Como clave tenenemos el nombre del equipo, y como valor otro diccionario con los datos de cada u no
equipos = {'TI': {'region':'Corea', 'victorias':6, 'derrotas':2}, 
           'G2 Esports': {'region':'Europa', 'victorias':4, 'derrotas':4}, 
           'JD Gaming': {'region':'China', 'victorias':5, 'derrotas':3}, 
           'Cloud9': {'region':'Norteamérica', 'victorias':3, 'derrotas':5}}

# Creamos una lista vacía para almacenar en orden los equipos
lista = []

# Recorremos el diccionario de equpos
for equipo, datos in equipos.items():

    # Si la lista está vacía
    if lista == []:

        # Añadimos el equipo que se está mirando, esto es para el primero solamente
        lista.append(equipo)

        # Nos saltamos esta iteración
        continue

    # Creamos un bucle con tantas iteraciones como elementos tiene la lista
    for i in range(len(lista)):

        # Si las victorias del equipo actual es mayor que las de la posición actual en la lista
        if datos['victorias'] > equipos[lista[i]]['victorias']:

            # Insertamos el equipo en esa posición desplazando el resto
            lista.insert(i, equipo)

            # Salimos de este bucle
            break
    else:

        # Si no es mayor que ninguno de los equipos en la lista, lo añadimos al final
        lista.append(equipo)

# Por cada equipo en la lista
for equipo in lista:

    # Mostramos por pantalla el resultado
    print(f"{equipo:10} - {equipos[equipo]['victorias']:2} victorias")