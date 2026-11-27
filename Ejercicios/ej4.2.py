# Mirabent Landero, Alejandro
# Ejercicio 4.2: Escriba un programa que solicite una contraseña (el texto de la contraseña no es importante) y solicite confirmación.
# Si las dos contraseña no coinciden, debe empezar de nuevo solicitando contraseña y confirmación.

# Creamos las variables donde almacenaremos la contraseña, la confirmación y la condición del bucle
contrasena = ""
confirmacion = ""
coincidencia = False

# Mientras la variables de coincidencia sea False ejecutamos lo siguiente
while coincidencia == False:

    # Solicitamos al usuario una contraseña
    contrasena = input("Introduzca la contraseña: ")

    # Le indicamos que la introduzca de nuevo
    confirmacion = input("Escríbala de nuevo para confirmar: ")

    # Si ambas son iguales
    if contrasena == confirmacion:

        # Cambiamos la condición a True para que pueda terminar el bucle
        coincidencia = True
    
    # Si no son iguales se lo indicamos al usuario y empezamos el bucle de nuevo
    else:
        print("No has introducido confirmación correctamente. Prueba de nuevo.")

# Cuando el bucle termine, mostramos un mensaje por pantalla
else:
    print(f"Todo correcto. La contraseña introducida es -> '{contrasena}'")