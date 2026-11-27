# Mirabent Landero, Alejandro
# Ejercicio 7.1: Consulta segura en un diccionario de estudiantes.
# Tienes un diccionario donde las claves son nombres de estudiantes y los valores son sus notas.
# El usuario debe escribir el nombre del estudiante, y el programa mostrará la nota.
# Si el nombre no está en el diccionario, debe manejar el error de forma elegante.

# Creamos un diccionario con datos
diccionario = {
    'Alejandro':{'matemáticas':9,'lengua':8,'biología':9},
    'Manoli':{'matemáticas':7,'lengua':9,'biología':8},
    'Maria':{'matemáticas':6,'lengua':10,'biología':7}
}

# Recorremos el bucle
while True:

    # Solicitamos datos al usuario
    entrada = input("Introduce el nombre del alumno/a (para terminar pulse '0'): ")

    # Si escribe 0 salimos del programa
    if entrada == "0":
        break
    
    # Bloque try-exception
    try:
        
        # Creamos una variable donde controlar el alumno que se busca
        alumno_encontrado = None

        # Recorremos el diccionario
        for alumno in diccionario:

            # Si encontramos al alumno lo almacenamos y dejamos de recorrer el diccionario
            if alumno.lower() == entrada.lower():
                alumno_encontrado = alumno
                break
        
        # Si no se encuentra al alumno, devolvemos un excepción
        if alumno_encontrado is None:
            raise Exception ("\33[31mEl alumno/a no se encuentra en la base de datos. Pruebe de nuevo\33[0m\n")

        # Mostramos los datos del alumno
        print(f"\nEl alumno/a {alumno_encontrado} tiene las siguientes calificaciones: ")
        
        for asignatura, nota in diccionario[alumno_encontrado].items():
            print(f"Asignatura: {asignatura} - Calificación: {nota}")
        else:
            print()

    # Capturamos la excepción y mostramos por pantalla un mensaje
    except Exception as error:
        print(error)

print("Fin del programa.")