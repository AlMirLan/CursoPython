# Mirabent Landero, Alejandro
# Ejercicio 3.9: Crea un diccionario de los 4 primeros equipos de League Of Legends que contenga: NOmbre, región, victorias, derrotas
# Muéstralos por pantalla
#   - Crea otro diccionario llamado "segunda_ronda" modificando los siguientes datos
#       - Suma una victoria al equipo TI y una derroa a Cloud9
#       - El equipo JD Gaming se retira, por lo que no debe aparecer en el nuevo diccionario
#       - Imprimie por pantalla el diccionario "segunda_ronda"


# Creamos el dicionario. Como clave tenenemos el nombre del equipo, y como valor otro diccionario con los datos de cada u no
equipos = {'TI': {'nombre':'TI','region':'Corea', 'victorias':6, 'derrotas':2}, 
           'G2 Esports': {'nombre':'G2 Esports','region':'Europa', 'victorias':4, 'derrotas':4}, 
           'JD Gaming': {'nombre':'JD Gaming', 'region':'China', 'victorias':5, 'derrotas':3}, 
           'Cloud9': {'nombre':'Cloud9', 'region':'Norteamérica', 'victorias':3, 'derrotas':5}}

# Mostramos los equipos
print("----Equipos----".center(72)) # Añadimos el center para que esté centrado, y 72 porque es lo máximo que ocupa la información de 1 equipo

# Añadimos un máximo de caracteres para que rellene con espacios y así quede todo centrado y sea más fácil visualizar los datos
print(f"Nombre: {equipos['TI']['nombre']:10} - Región: {equipos['TI']['region']:12} - Victorias: {equipos['TI']['victorias']:2} - Derrotas: {equipos['TI']['derrotas']:2}")
print(f"Nombre: {equipos['G2 Esports']['nombre']:10} - Región: {equipos['G2 Esports']['region']:12} - Victorias: {equipos['G2 Esports']['victorias']:2} - Derrotas: {equipos['G2 Esports']['derrotas']:2}")
print(f"Nombre: {equipos['JD Gaming']['nombre']:10} - Región: {equipos['JD Gaming']['region']:12} - Victorias: {equipos['JD Gaming']['victorias']:2} - Derrotas: {equipos['JD Gaming']['derrotas']:2}")
print(f"Nombre: {equipos['Cloud9']['nombre']:10} - Región: {equipos['Cloud9']['region']:12} - Victorias: {equipos['Cloud9']['victorias']:2} - Derrotas: {equipos['Cloud9']['derrotas']:2}")

# Creamos otro diccionario
segunda_ronda = equipos.copy()

# Sumamos una victoria al equipo TI
segunda_ronda['TI']['victorias'] += 1

# Sumamos una derrota al equipo Cloud9
segunda_ronda['Cloud9']['derrotas'] += 1

# Borramos el equipo JD Gaming
del segunda_ronda['JD Gaming']

# Imprimimos el diccionario "segunda_ronda" por pantalla. Uso otra forma utilizando un for, que todavía no hemos dado en clase por ocupar menos código
# Separamos el espaciado porque sino el center no realiza su trabajo
print("\n","----Equipos Segunda Ronda----".center(72))

# Creamos una plantilla con parámetros y el espacio máximo a ocupar
plantilla = "Nombre: {nombre:10} - Región: {region:12} - Victorias: {victorias:2} - Derrotas: {derrotas:2}"

# Recorremos la lista de equipos
for equipo in segunda_ronda:

    # Por cada equipo, le pasamos a la plantilla los campos para rellenarla y mostrarla por pantalla
    print(plantilla.format(**segunda_ronda[equipo]))
