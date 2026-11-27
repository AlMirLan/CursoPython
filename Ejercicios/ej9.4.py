# Mirabent Landero, Alejandro
# Ejercicio 9.4: En el fichero bandas_sonoras json hay guardados los datos bandas
# sonoras de varios juegos
# Debéis a brir el fichero para ver los datos que contiene
# Basado en la información de este fichero json debéis hacer un programa que
# muestre al usuario las siguientes opciones:
# • Mostrar todos los juegos disponibles en el fichero
# • Buscar juegos por compositor
# • Listar todas las canciones de un juego específico
# • Añade nuevos juegos (evitando duplicados) Los guarda en el propio JSON
import json

# Mostramos el menú
while True:
    print("\nMenú principal: ")
    print("1- Mostrar todos los juegos: ")
    print("2- Buscar por compositor: ")
    print("3- Listar todas las canciones de un juego: ")
    print("4- Añadir nuevo juego: ")
    print("5- Salir")

    # Pedimos una opción al usuario
    opcion = input("Introduce una opción: ")

    match opcion:
        case "1":
            try:

                # Abrimos el archivo como lectura
                with open("bandas_sonoras.json", "r") as file:

                    # Cargamos los datos
                    file = json.load(file)

                    print("\nListado de juegos:")

                    # Mostramos los juegos por pantalla
                    for juego in file:
                        print(f"\33[32m- {juego['juego']}\33[0m")

            except FileNotFoundError:
                print("\33[31mEl archivo no está disponible.\33[0m")

        case "2":
            try:

                # Pedimos al usuario el nombre del compositor 
                entrada = input("Introduce el compositor: ")

                # Creamos una lista para almacenar los juegos donde aparece ese compositor
                lista_juegos = list()

                # Variable para almacenar su nombre correcto
                compositor = None

                # Abrimos el archivo en solo lectura
                with open("bandas_sonoras.json", "r") as file:

                    file = json.load(file)

                    # Comprobamos en cada juego el compositor, si coincide lo guardamos en la lista y el nombre del compositor en su variable
                    for juego in file:
                        if entrada.lower() == juego['compositor'].lower():
                            lista_juegos.append(juego['juego'])
                            compositor = juego['compositor']

                    # Si no se encuentra ningún juego lo indicamos
                    else:
                        print(f"\33[31mNo se ha encontrado ningún juego con el compositor {entrada if compositor == None else compositor}\33[0m" if lista_juegos == [] else f"\33[32mListado de juegos del compositor '{compositor}': \n-{"\n".join(lista_juegos)}\33[0m")
            except FileNotFoundError:
                print("\33[31mEl archivo no está disponible.\33[0m")

        case "3":
            try:

                # Variable para controlar si hemos encontrado el juego
                encontrado = False

                # Solicitamos al usuario que introduzca el nombre
                entrada = input("Introduce el nombre del juego: ")

                # Abrimos el archivo en modo lectura
                with open("bandas_sonoras.json", "r") as file:

                    file = json.load(file)

                    # Buscamos el juego por su nombre y si lo encontramos mostramos sus canciones por pantalla
                    for juego in file:
                        if entrada.lower() == juego['juego'].lower():
                            encontrado = True
                            print(f"\33[32mLista de canciones del juego '{juego['juego']}': \n-{"\n-".join(juego['canciones'])}\33[0m")
                        
                        if encontrado:
                            break
                        
                    # Si no lo encontramos lo indicamos.
                    if not encontrado:
                        print(f"\33[31mNo se ha encontrado el juego '{entrada}'.\33[0m")
            except FileNotFoundError:
                print("\33[31mEl archivo no está disponible.\33[0m")
    
        case "4":
            try:
                while True:

                    # Solicitamos el nombre del juego
                    nombre_juego = input("Introduce el nombre del juego: ")
                    
                    # Abrimos el archivo en modo lectura
                    with open("bandas_sonoras.json", "r") as file:
                        datos = json.load(file)

                        # Variable para controlar si existe el nombre
                        existe = False

                        # Comprobamos si existe y si es así lo indicamos
                        for juego in datos:
                            if nombre_juego.lower() == juego['juego'].lower():
                                print(f"\33[31mEl juego '{juego['juego']}' ya existe. Prueba otro.\33[0m")
                                existe = True
                                break
                        
                        # Si existe nos saltamos esta iteración para solicitar de nuevo el nombre
                        if existe:
                            continue

                        # Solicitamos el nombre del compositor
                        compositor = input("Introduce el nombre del compositor: ")

                        while True:
                            
                            # Solicitamos el año y comprobamos si es un número y si corresponde a los años donde ya existían los videojuegos
                            anio = input("Introduce el año: ")
                            if anio.isdigit() and int(anio) > 1971:
                                anio = int(anio)
                                break
                            print("\33[31mValor inválido. Prueba de nuevo.\33[0m")

                    # Creamos una lista vacía para almacenar las canciones
                    canciones = []

                    # Solicitamos al usuario canciones y las añadimos a la lista, indicándole que escriba "fin" para terminar
                    print("Introduce las canciones (escribe 'fin' para terminar): ")
                    while True:
                        cancion = input("- ")
                        if cancion.lower() == "fin":
                            break
                        canciones.append(cancion)

                    # Almacenamos los datos solicitados en una variable
                    nuevo_juego = {"juego":nombre_juego,
                                   "compositor": compositor,
                                   "año": anio,
                                   "canciones": canciones}
                    
                    # Añadimos el nuevo juego a los datos del fichero
                    datos.append(nuevo_juego)

                    # Abrimos el fichero en modo escritura
                    with open("bandas_sonoras.json", "w") as file:

                        # Almacenamos todos los datos sobreescribiendo los anteriores
                        json.dump(datos, file, indent=4)

                    # Indicamos por pantalla que todo ha ido bien
                    print(f"\33[32mJuego '{nombre_juego}' añadido correctamente.\33[0m")
                    break
            except FileNotFoundError:
                print("\33[31mEl archivo no está disponible.\33[0m")
            except Exception as error:
                print(error)

        case "5":
            print("Fin del programa.")
            break
        
        case _:
            print("Opción inválida.")