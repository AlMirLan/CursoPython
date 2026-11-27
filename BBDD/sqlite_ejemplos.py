import sqlite3

# Ver que version tenemos
print(sqlite3.sqlite_version)

# Conectar a la base de datos (o crearla si no existe)
db_name = "./BBDD/mi_base_de_datos.db"

# Creamos una conexión
conn = sqlite3.connect(db_name)

# Creamos un cursor
cursor = conn.cursor()

# Creamos una tabla
cursor.execute('''
    CREATE TABLE IF NOT EXISTS usuarios(
               id INTEGER PRIMARY KEY,
               nombre TEXT,
               edad INTEGER
               )
''')

# Insertamos datos
# Lo comento porque si lo ejecuto varias veces añade las líneas cada vez
#cursor.execute("INSERT INTO usuarios (nombre, edad) VALUES (?,?)", ('Juan', 30))
#cursor.execute("INSERT INTO usuarios (nombre, edad) VALUES (?,?)", ('Alejandro', 32))

# Seleccionar datos
cursor.execute("SELECT * FROM USUARIOS")

print("\nRecorridos con un for y fetchall:")
# Recorrer los datos almacenados en cursor
for fila in cursor.fetchall():
    print(f"Línea entera: {fila}")
    print(f"Posición 1: {fila[1]}")

# Seleccionamos datos ordenando por edad
print("\nOrdenados por edad:")
for row in cursor.execute("SELECT * FROM USUARIOS ORDER BY edad"):
    print(row)

# Buscamos el ID 1 con WHERE id = 1
# fetchone() nos devuelve 1 registro
print(cursor.execute("SELECT id, nombre FROM usuarios WHERE id=1").fetchone())
# fetchone()[0] nos devuelve el primer registro y el primer elemento (el ID)
print(cursor.execute("SELECT id, nombre FROM usuarios WHERE id=1").fetchone()[0])

# Aplicamos los cambios
conn.commit()

# Cerrar la conexión
conn.close()

# COPIAR una base de datos existente a otra:
# def progress(status, remaining, total):
#   print(f"COpied {total-remaining} of {total} pages...")
# con = sqlite3.connect("base_de_datos.db")
# bck = sqlite3.connect("backup.db")
# with bck:
#   con.backup(bck, pages=1, progress = progress)
# bck.close()
# con.close()


# COPIAR una base de datos en memoria:
# source = sqlite3.connect("base_de_datos.db")
# dest = sqlite3.connect(":memory")
# source.backup(dest)

# EXCEPCIONES
# PADRE -> DatabaseError: error genérico
# Subclases ->
# IntegrityError: por ejemplo la comprobación de una clave foránea falla
# Programming Error: base de datos no existe, sentencia SQL incorrecta, parámetros pasados no corresponden
# OperationalError: desconexión, transacción no procesada, etc. 
# NotSupportedError: método o API de base de datos no soportado.

# Tipos de datos de Python con equivalencia a SQLite
# None = NULL
# int = INTEGER
# float = REAL
# str = TEXT
# bytes = BLOB
# Por defecto a la inversa también funciona

