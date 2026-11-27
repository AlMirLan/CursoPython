# Mirabent Landero, Alejandro
# Ejercicio 10.1: Crear un programa que permita:
# • Crear una base de datos " estudiantes.db
# • Crear una tabla llamada alumnos con campos:
#   -id (entero, clave primaria, autoincremental
#   -nombre (texto)
#   -edad (entero)
#   -curso (texto)
# • Insertar nuevos alumnos
# • Listar todos los alumnos
# • Buscar alumnos por nombre
# • Modificar la edad o el curso de un alumno
# • Eliminar un alumno por ID

import sqlite3

# Conectamos a la base de datos o la creamos si no existe
db_name = "./BBDD/estudiantes.db"

# Creamos una conexión

# conn = sqlite3.connect(db_name)

# Creamos un cursor
# cursor = conn.cursor()

# Creamos una tabla
# cursor.execute("""
#     CREATE TABLE IF NOT EXISTS alumnos(
#                id INTEGER PRIMARY KEY,
#                nombre TEXT,
#                edad INTEGER,
#                curso TEXT)
# """)

# Insertamos unos alumnos de prueba y luego lo comento para que no los introduzca de nuevo
# al ejecutar el programa otra vez
# cursor.execute("INSERT INTO alumnos(nombre, edad, curso) VALUES ('Alejandro', 32, 'Python')")
# cursor.execute("INSERT INTO alumnos(nombre, edad, curso) VALUES ('Manoli', 32, 'Journaling')")
# cursor.execute("INSERT INTO alumnos(nombre, edad, curso) VALUES ('Maria', 26, 'Pintura')")

# conn.commit()
# conn.close()

def insertar(nombre, edad, curso):
    with sqlite3.connect(db_name) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO alumnos(nombre, edad, curso) VALUES (?,?,?)",
            (nombre, edad, curso)
        )

def listar():
    with sqlite3.connect(db_name) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM alumnos")

        for id, nombre, edad, curso in cursor.fetchall():
            print(f"ID: {id:2} - Nombre: {nombre:10} - Edad: {edad:2} - Curso: {curso:20}")

def buscar(nombre):
    with sqlite3.connect(db_name) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM alumnos WHERE nombre = ? COLLATE NOCASE",
            (nombre,)
        )
        return cursor.fetchall()

def buscar_id(id):
    with sqlite3.connect(db_name) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM ALUMNOS WHERE id=?", (id, )
        )
        return cursor.fetchall()

def modificar_edad(id_alumno, nueva_edad):
    id_alumno = int(id_alumno)
    nueva_edad = int(nueva_edad)

    with sqlite3.connect(db_name) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE alumnos SET edad = ? WHERE id = ?",
            (nueva_edad, id_alumno)
        )

def modificar_curso(id_alumno, nuevo_curso):
    with sqlite3.connect(db_name) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE alumnos SET curso = ? WHERE id = ?",
            (nuevo_curso, id_alumno)
        )

def eliminar(id_alumno):
    with sqlite3.connect(db_name) as conn:
        cursor = conn.cursor()
        cursor.execute(
            "DELETE FROM alumnos WHERE id = ?",
            (id_alumno,)
        )

while True:
    print("\nMenú Principal: ")
    print("1- Insertar alumno: ")
    print("2- Listar alumnos: ")
    print("3- Buscar alumno: ")
    print("4- Modificar edad: ")
    print("5- Modificar curso: ")
    print("6- Eliminar alumno: ")
    print("7- Salir: ")

    opcion = input("Introduce una opcion: ")

    match opcion:
        case "1":
            pass
        case "2":
            listar()
        case "3":
            entrada = input("Introduce el nombre del alumno: ")
            resultado = buscar(entrada)

            if resultado:
                for id, nombre, edad, curso in resultado:
                    print(
                        f"\33[32mID: {id} - Nombre: {nombre} - Edad: {edad} - Curso: {curso}\33[0m"
                    )
            else:
                print("\33[31mNo se encontraron alumnos.\33[0m")
        case "4":
            while True:
                id = input("Introduce el id del alumno: ")

                if id.isdigit() and int(id) > 0:
                    alumno = buscar_id(id)

                    if alumno:
                        while True:
                            edad = input("Introduce la nueva edad: ")
                            if edad.isdigit() and int(edad) > 0:
                                edad = int(edad)
                                modificar_edad(id, edad)
                                break
                            else:
                                print("Edad inválida. Prueba de nuevo.")
                    resultado = buscar_id(id)
                    if resultado:
                        for id, nombre, edad, curso in resultado:
                            print(
                                f"\33[32mID: {id} - Nombre: {nombre} - Edad: {edad} - Curso: {curso}\33[0m"
                            )
                    break
                else:
                    print("ID inválido. Prueba de nuevo.")
        case "5":
            while True:
                id = input("Introduce el id del alumno: ")

                if id.isdigit() and int(id) > 0:
                    alumno = buscar_id(id)

                    if alumno:
                        while True:
                            curso = input("Introduce el nuevo curso: ")
                            if curso != "":
                                modificar_curso(id, curso)
                                break
                            else:
                                print("Curso inválido. Prueba de nuevo.")
                    resultado = buscar_id(id)
                    if resultado:
                        for id, nombre, edad, curso in resultado:
                            print(
                                f"\33[32mID: {id} - Nombre: {nombre} - Edad: {edad} - Curso: {curso}\33[0m"
                            )
                    break
                else:
                    print("ID inválido. Prueba de nuevo.")
        case "6":
            while True:
                id = input("Introduce el id del alumno: ")

                if id.isdigit() and int(id) > 0:
                    alumno = buscar_id(id)

                    if alumno:
                        while True:
                            confirmacion = input("Seguro que desea eliminar al alumno? (escriba Si o No): ")
                            if confirmacion.lower() == "si":
                                eliminar(int(id))
                                break
                else:
                    print("ID inválido. Prueba de nuevo.")
                break
        case "7":
            print("\nPrograma finalizado.")
            break
        case _:
            print("\nOpción inválida.")
