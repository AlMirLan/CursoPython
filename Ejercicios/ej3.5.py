# Mirabent Landero, Alejandro
# Ejercicio 3.5: Con la lista del ejercicio anterior:
#   - Elimina el último elemento
#   - Imprime por pantalla el equipo ganador (el primero)
#   - Ordena los equipos alfabéticamente y almacénalos en otra lista llamada "equipos1". Muéstrala por pantalla
#   - Invierte la lista, es decir, el primer elemento será el último
#   - Extrae los 2 últimos elementos (slicing), almacénalos en otra lista y muéstralos por pantalla

equipos = ['McLaren', 'Ferrari', 'Red Bull Racing', 'Mercedes' , 'Aston Martin']

# Borramos el último elemento d ela lista
equipos.pop()

# Imprimimos el equipo ganador (el primero)
print(f"El equipo ganador es -> {equipos[0]}")

# Ordenamos los equipos alfabéticamente y los almacenamos en otra lista llamada "equipos1" mostrándola por pantalla
equipos1 = equipos.copy()
equipos1.sort()
print(f"Lista equipos1 -> {equipos1}")

# Invertimos la lista, como no se especifica que lista, invierto la que se acaba de crear
equipos1.reverse()

# Extraemos los 2 últimos elementos, los almacenamos en otra lista y los mostramos por pantalla
# He usado la lista "equipos1" porque no se vuelve a especificar de que lista
equipos2 = equipos1[-2:]
print(f"Lista con los 2 últimos elementos -> {equipos2}")