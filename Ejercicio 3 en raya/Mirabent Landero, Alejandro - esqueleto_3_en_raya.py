# Importamos random para que la máquina seleccione posiciones aleatorias
import random

def muestra_tablero(board):
    """
    Muestra por pantalla el tablero pasado como parámetro (board)
    """
    # Muestra por pantalla el tablero pasado como parámetro (board)
    #TODO  completar el código aquí
    # Recorremos el tablero
    for num_fila, fila in enumerate(board):
        
        # Impimimos el contenido de cada fila unido por una |
        print(" | ".join(fila))

        # Si la fila es menor a imprimimos un separador horizontal
        if num_fila < 2:
            print("---------")


    # pass     #comentar esta línea cuando hayáis añadido código


def lista_de_pos_vacias(board):
    """
    Devuelve una lista de las posiciones vacías dentro del tablero proporcionado
    """
    # funcion para comprobar espacios libres
    
    # Creamos una lista vacía
    vacios=[]

    # Recorremos las fichas
    for i in range(3):

        # Recorremos las posiciones dentro de cada fila
        for j in range (3):

            # Si el contenido está vacío
            if board[i][j]==" ":

                # Almacenamos esa posición en la lista
                vacios.append([i,j])
   
    # Devolvemos la lista de posiciones vacías
    return vacios


def entra_movimiento(board):
    """
    Función que solicita al usuario un movimiento y lo introduce en el tablero proporcionado
    """
    # funcion para que el usuario introduzca su movimiento

    # Diccionario de posiciones de un tablero
    posiciones={1:(0,0),2:(0,1),3:(0,2),4:(1,0),5:(1,1),6:(1,2),7:(2,0),8:(2,1),9:(2,2)}

    # falta tener en cuenta excepciones, como no introducir carácter válido
    # aquí, de momento, consideramos que es correcto
    #TODO  completar el código aquí

    # Creamos una lista vacía para mostrarle al usuario las opciones disponibles
    disponibles = []

    # Almacenamos las posiciones vacías del tablero
    posiciones_disponibles = lista_de_pos_vacias(board)

    # Recorremos el diccionario de posiciones totales
    for num, posicion in posiciones.items():

        # Si la posición está en el listado de posiciones vacías del tablero
        if list(posicion) in posiciones_disponibles:

            # Almacenamos la clave correspondiente del diccionario
            disponibles.append(num)
    
    # Mientas que sea True
    while True:

        # Solicitamos al usuario el movimiento que desea hacer, mostrándole la lista de opciones
        entrada = input(f"Introduce una posición de las disponibles -> {", ".join(map(str, disponibles))}: ")

        # Si lo introducido es un número en string y si ese número pasado a int está en la lista de opciones
        if entrada.isdigit() and int(entrada) in disponibles:

            # Creamos una variable para almacenar el movimiento
            movimiento = int(entrada)

            # Ahora extraemos las 'coordenadas' de la posición
            fila, columna = posiciones[movimiento]

            # En esa posición del tablero, introducimos ese movimiento, pintándolo de color
            board[fila][columna] = "\033[31mX\033[0m"

            # Salimos del bucle
            break

        # Si no es un dígito y tampoco estuviese dentro del listado de opciones
        else:

            # Mostramos al usuario un mensaje
            print("Movimiento no válido.")


def dibuja_movimiento_maquina(board):
    """
    Realiza el movimiento de la máquina seleccionando al azar una posición entre las disponibles
    """
    #TODO funcion para pintar el movimiento de la máquina
    # tomamos, de las casillas vacías, una posición random

    # Almacenamos las posiciones disponibles en el tablero
    posiciones_disponibles = lista_de_pos_vacias(board)

    # Si las posiciones disponibles no está vacío
    if posiciones_disponibles != []:

        # Mostramos un mensaje+
        print("\nTurno de la máquina:")

        # Seleccionamos de forma aleatoria una posición disponible y guardamos sus coordenadas
        fila, columna = random.choice(posiciones_disponibles)

        # Almacenamos ese movimiento en el tablero, pintándolo de color para diferenciar de los movimientos del jugador
        board[fila][columna] = "\033[33mO\033[0m"

    #pass     #comentar esta línea cuando hayáis añadido código


def victoria_para(board, ficha):
    """
    Comprueba si en el tablero proporcionado, la ficha del jugador o máquina han ganado
    """
    # funcion para comprobar quien gana, debe devolver un true o false
    # Diccionario con las posiciones y su valor dentro de la cuadrícula
    posiciones={(0,0):1,(0,1):2,(0,2):3,(1,0):4,(1,1):5,(1,2):6,(2,0):7,(2,1):8,(2,2):9}

    # combinaciones de victorias posibles
    victorias=({1,2,3},{4,5,6},{7,8,9},{1,4,7},{2,5,8},{3,6,9},{1,5,9},{3,5,7})  
    
    # guardamos las casillas que el jugador "ficha" tiene ocupadas
    casillas_ficha=set()
    
    #TODO  completar el código aquí

    # Recorremos el diccionario de posiciones
    for casilla in posiciones:

        # Almacenamos las coordenadas
        fila, columna = casilla

        # Si esa posición contiene la ficha proporcionada
        if ficha in board[fila][columna]:

            # Añadimos a las casillas ocupadas por ese jugador, esa ficha
            casillas_ficha.add(posiciones[casilla])

    #vemos si las posibles victorias están en el conjunto de victorias
    
    #TODO  completar el código aquí
    # Recorremos las combinaciones de victorias
    for victoria in victorias:

        # Si la victoria se encuentra y la ficha es del jugador
        if victoria.issubset(casillas_ficha) and ficha == "X":
           
           # Mostramos un mensaje por pantalla
           print("\nEl JUGADOR gana!")

           # Devolvemos True
           return True
        
        # Si la victoria se encuentra y la ficha es de la máquina
        elif victoria.issubset(casillas_ficha) and ficha == "O":

            # Mostramos un mensaje por pantalla
            print("\nLa MÁQUINA gana!")

            # Devolvemos True
            return True
    


def jugar():
    """
    Núcleo del programa donde se ejecutará todo
    """
    # creamos matriz de 3x3 inicializada a vacíos
    tablero = [[" " for c in range(3)] for d in range(3)]  
    print("Vamos a jugar al 3 en raya. ¡Mucha suerte!")

    # Creamos una variable para controlar cuando haya ganado alguien
    validacion = False
   #TODO inicializacion del juego

    # Mostramos el tablero inicial, vacío
    muestra_tablero(tablero)

    # Mientras validación sea False
    while not validacion:
        
        # Si el tablero está lleno
        if lista_de_pos_vacias(tablero) == []:

            # Mostramos un mensaje y terminamos la partida en empate
            print("\nEmpate!")
            break
        # Le pedimos movimiento al usuario
        entra_movimiento(tablero)

        # Mostramos el tablero
        muestra_tablero(tablero)

        # Comprobamos si el usuario ha ganado
        if victoria_para(tablero,"X"):
            validacion = True
            break

        # La máquina hace su movimiento
        dibuja_movimiento_maquina(tablero)

        # Mostramos el tablero
        muestra_tablero(tablero)

        # Comprobamos si el usuario ha ganado
        if victoria_para(tablero,"O"):
            validacion = True
            break
    
    # Mostramos un mensaje por pantalla
    print("---------\nPartida terminada.")

# PROGRAMA PRINCIPAL
jugar()
