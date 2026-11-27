# Mirabent Landero, Alejandro
# Ejercicio 3.3: Escribir un programa que:
#   - Pregunte al usuario la fecha de su nacimiento en formato dd/mm/aaaa
#   - Muestre por pantalla, el día, el mes y el año. (algo de slicing y format o cambio de tipo)

entrada = input("Introduce tu fecha de nacimiento con el formato dd/mm/aaaa: ")
print(f"Fecha introducida: {entrada}")
print(f"""Fecha por partes:
Día -> {entrada[0:2]}
Mes -> {entrada[3:5]}
Año -> {entrada[6:]}""")



# Por partes
# entrada = input("Introduce tu fecha de nacimiento con el formato dd/mm/aaaa: ")
# dia = entrada[0:2]
# mes = entrada[3:5]
# anio = entrada[6:]
# print("Fecha introducida: ", entrada)
# print("Dia: ", dia)
# print("Mes: ", mes)
# print("Año: ", anio)