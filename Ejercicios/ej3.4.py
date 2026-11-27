# Mirabent Landero, Alejandro
# Ejercicio 3.4:
#   - Crea una lista llamada "equipos" con los 5 primeros equipos clasificados en el mundial de F1. Los equipos son los siguientes:
#    McLaren, Ferrari, Red Bull Racing, Mercedes, Aston Martin.
#   - Muestra por pantalla los equipos en una línea y separados por ";"

# Solución 1
equipos = ['McLaren', 'Ferrari', 'Red Bull Racing', 'Mercedes' , 'Aston Martin']
print("Listado de los equipos clasificados: {}; {}; {}; {}; {}".format(equipos[0], equipos[1], equipos[2], equipos[3], equipos[4]))

# Solución 2
print(f"Listado de los equipos clasificados: {equipos[0]}; {equipos[1]}; {equipos[2]}; {equipos[3]}; {equipos[4]}")

# Solución más óptima, creo yo
print("Listado de los equipos clasificados:","; ".join(equipos))