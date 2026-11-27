# Mirabent Landero, Alejandro
# Ejercicio 9.3: Un veterinario nos ha pedido crear un fichero gatos json con datos para su historial 
# médico, que consulta a través de un pequeño programa.
#Datos de los gatos:
# • Misu raza Siames 3 años, colores blanco y gris
# • Nina, raza Maine Coon 5 años, colores naranja y blanco
# • Leo, raza Bengala, 2 años, colores marrón y negro
# • Luna, raza Persa, 4 años, colores gris y blanco
# • Mimi, raza Siames 3 años, colores blanco y gris
# Opcional
# -Añadir un menú para poder consultar datos de los gatos, buscando por nombre
# -El menú también debe permitir añadir un nuevo gato con sus datos
# -Solicitar una raza y devolver el número de gatos que hay de esa raza
import json

# Generamos el diccionario inicial de gatos
gatos_iniciales = [{
    'nombre': 'Misu',
    'raza':'Siames',
    'edad': 3,
    'colores': 'blanco y gris'
},
{
    'nombre': 'Nina',
    'raza':'Maine Coon',
    'edad': 5,
    'colores': 'naranja y blanco'
},
{
    'nombre': 'Leo',
    'raza':'Bengala',
    'edad': 2,
    'colores': 'marrón y negro'
},
{
    'nombre': 'Luna',
    'raza':'Persa',
    'edad': 4,
    'colores': 'gris y blanco'
},
{
    'nombre': 'Mimi',
    'raza':'Siames',
    'edad': 3,
    'colores': 'blanco y gris'
}]

# Creamos el archivo con los datos
with open("gatos.json", "w") as file:
    json.dump(gatos_iniciales, file, indent=4)

while True:
    print("\nMenú principal: ")
    print("1- Consultar gato: ")
    print("2- Añadir gato: ")
    print("3- Comprobar raza: ")
    print("4- Consultar todos los gatos: ")
    print("5- Salir")

    # Solicitamos una opción al usuario
    opcion = input("\nElige una opción: ")

    # Si coincide con algunas de las opciones, ejecutamos el siguiente código
    match opcion:
        case "1":

            # Le pedimos al usuario el nombre del gato a buscar
            buscar = input("Introduce el nombre del gato a buscar: ")
            try: 
                
                # Abrimos el archivo como lectura
                with open("gatos.json", "r") as file:
                    file = json.load(file)

                    # Controlamos si el gato se encuentra
                    encontrado = False

                    # Recorremos los gatos y si coincide, marcamos encontrado a True y mostramos por pantalla sus datos
                    for gato in file: 
                        if buscar.lower() == gato['nombre'].lower():
                            encontrado = True
                            print(f"""\n\33[32mDatos de {gato['nombre']}: 
-Raza: {gato['raza']}
-Edad: {gato['edad']}
-Colores: {gato['colores']}\33[0m""")
                    else:

                        # Si no se ha encontrado lo indicamos por pantalla
                        if not encontrado:
                            print(f"\33[31mEl gato '{buscar}' no está en la base de datos.\33[0m")
            except FileNotFoundError:
                print("\33[31mEl archivo no está disponible.\33[0m")
        
        case "2":

            # Solicitamos los datos al usuario y creamos un bucle para verificar la edad
            nombre = input("Introduzca el nombre: ")
            raza = input("Introduzca la raza: ")
            while True:
                edad = input("Introduzca la edad: ")
                if edad.isdigit() and int(edad) > 0:
                    edad = int(edad)
                    break
                else:
                    print("Introduce una edad válida.")
            colores = input("Introduce los colores: ")

            # Almacenamos los datos en una variable
            gato_nuevo = {'nombre': nombre, 'raza': raza, 'edad':edad, 'colores':colores}
            try:

                # Abrimos como lectura el archivo
                with open("gatos.json", "r") as file:

                    # Guardamos los datos en una variable
                    gatos = json.load(file)
            except FileNotFoundError:
                gatos = []
                print("\33[31mArchivo no encontrado\33[0m")
            
            # Añadimos el nuevo gato al final
            gatos.append(gato_nuevo)

            # Sobreescribimos el fichero con los nuevos datos
            with open("gatos.json", "w") as file:
                json.dump(gatos, file, indent=4)

            print("\33[32mGato añadido correctamente.\33[0m")
            
        case "3":

            # Solicitamos la raza al usuario
            raza = input("¿Qué raza desea comprobar?: ")
            try:

                # Abrimos el archivo como lectura
                with open("gatos.json", "r") as file:

                    # Cargamos los datos y creamos un contador
                    file = json.load(file)
                    contador = 0

                    # Recorremos los gatos comparanzo la raza y aumentando el contador con cada coincidencia
                    for gato in file:
                        if raza.lower() == gato['raza'].lower():
                            contador += 1
                            raza = gato['raza']
                    else:

                        # Mostramos la información por pantalla
                        print(f"\33[32mExisten {contador} {'gato' if contador == 1 else 'gatos'} con la raza {raza}.\33[0m")
            except FileNotFoundError:
                print("\33[31mArchivo no encontrado.\33[0m")

        case "4": 
            try: 

                # Abrimos el archivo como lectura, cargamos los datos y los mostramos por pantalla
                with open("gatos.json", "r") as file:
                    file = json.load(file)
                    for gato in file: 
                        print(f"""\n\33[32mDatos de {gato['nombre']}: 
-Raza: {gato['raza']}
-Edad: {gato['edad']}
-Colores: {gato['colores']}\33[0m\n""")
            except FileNotFoundError:
                print("\33[31mEl archivo no está disponible.\33[0m")

        case "5":

            # Salimos del programa
            print("Fin del programa.")
            break

        case _:

            # Opción por defecto si no se introduce una opción válida
            print("Opción inválida.")