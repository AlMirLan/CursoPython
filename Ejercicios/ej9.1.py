# Mirabent Landero, Alejandro
# Ejercicio 9.1: Realizar un programa que pregunte al usuario una lista de parámetros de configuración de una aplicación y la guarde en un fichero
# llamado configuracion.txt
# Algunos ejemplos de parámetros de configuración que se puedan guardar son: 
# nombre de usuario, idioma, preferencias, tema, moneda, ...
# Ejemplo: nombre = Luis
# En el mismo programa, añadir la lectura del fichero hasta encontrar uno de esos parámetros (que no sea el primero)

import os

configuracion = ("nombre", "idioma", "tema", "moneda", "preferencias")

while True:
    # Menú CLI
    print("\nConfiguración de la aplicación")
    print("1- Guardar configuración")
    print("2- Buscar parámetro")
    print("3- Ver archivo de configuración")
    print("4- Eliminar archivo de configuración")
    print("5- Salir")

    opcion = input("\nElige una opción: ")

    match opcion:

        case "1": # Guardar configuración
            print(f"Parámetros disponibles: {configuracion}")
            with open("configuracion.txt", "w") as archivo:
                for parametro in configuracion:
                    valor = input(f"{parametro}: ")
                    archivo.write(f"{parametro}:{valor}\n")
            print("\nConfiguración guardada en 'configuracion.txt'.")

        case "2": # Buscar parámetro
            buscar = input("¿Qué parámetro quieres buscar? ")
            encontrado = False
            try:
                with open("configuracion.txt", "r") as archivo:
                    for linea in archivo:
                        clave, valor = linea.strip().split(":", 1) # 1ra coincidencia, por si el usuario mete el caracter ":" literalmente
                        if clave == buscar:
                            print(f"\n¡Encontrado! {clave}: {valor}")
                            encontrado = True
                            break
                if not encontrado:
                    print(f"\nEl parámetro '{buscar}' no existe.")
            except FileNotFoundError:
                print("No existe el archivo. Guarda primero una configuración.")

        case "3":  # Visualizar el archivo completo
            try:
                with open("configuracion.txt", "r") as archivo:
                    contenido = archivo.read()
                    if contenido:
                        print("\nContenido del archivo:\n")
                        print(contenido)
                    else:
                        print("\nEl archivo está vacío.")
            except FileNotFoundError:
                print("No existe el archivo. Guarda primero una configuración.")

        case "4":  # Eliminar archivo de configuración
            try:
                os.remove("configuracion.txt")
                print("Archivo de configuración eliminado.")
            except FileNotFoundError:
                print("El archivo no existe.")

        case "5": # Salir
            print("Saliendo...")
            break

        case _: # Opción por defecto
            print("Opción no válida.")
