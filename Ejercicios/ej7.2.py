# Mirabent Landero, Alejandro
# Ejercicio 7.2: Crea un programa que gestione un inventario El inventario será un diccionario
# donde cada clave es el nombre del producto y el valor es un diccionario con:
# { "cantidad": int,
#   "precio: float"
#}

# El programa debe:
# 1
# Mostrar un menú con opciones para consultar, agregar, eliminar y vender
# productos
# 2
# Manejar correctamente los errores, como:
# •
# Producto inexistente
# •
# Datos mal introducidos
# •
# Intentar vender más unidades de las disponibles

# Creamos unas clases para los distintos tipos de errores
class ProductoExistenteError(Exception):
    pass

class ProductoNoExisteError(Exception):
    pass

class StockInsuficienteError(Exception):
    pass

class DatoInvalidoError(Exception):
    pass

# Creamos un stock inicial de productos
productos = {"Macarrones":{"cantidad":3, "precio":4.5},
             "PS5":{"cantidad":2, "precio":800},
             "Pizza":{"cantidad":25, "precio":6},
             "Tablero Teburu":{"cantidad":4, "precio":160},
             "Coche":{"cantidad":1, "precio":9999},}

# Creamos un listado de las opciones a mostrar en el menú
opciones = {1:'Consultar', 2: 'Agregar', 3:'Eliminar', 4:'Vender Productos', 5:'Salir'}

def consultar():
    """
    Devuelve el listado de los productos, sus cantidades y precio
    """
    print("\nListado de productos:")
    for producto, valores in productos.items():
         print(f"{producto:15} - Cantidad: {valores['cantidad']:3} - Precio: {valores['precio']:6}€")
    print()

def agregar():
    """
    Pide datos al usuario para introducir nuevos productos en el diccionario
    """
    while True:
        try:
            
            # Controlamos si el producto existe
            existe = False

            # Pedimos al usuario que indique el nombre del producto
            nombre = input(f"Escriba el nombre del producto que quiere añadir: ")
            
            # Comprobamos si existe el producto en el diccionario
            for producto in productos.keys():
                if nombre.lower() == producto.lower():
                    existe = True
                    break

            # Si existe mostramos un error al usuario indicándoselo
            if existe:
                raise ProductoExistenteError("\33[31mEse producto ya existe en la base de datos. Introduce otro.\33[0m\n")
            
            # Si no existe salimos del bucle
            break

        except ProductoExistenteError as error:
            print(error)
        except Exception:
            print("\33[31mEse producto ya existe en la base de datos. Introduce otro.\33[0m\n")

    while True:
        try:

            # Solicitamos al usuario la cantidad del producto que agrega al diccionario
            cantidad = int(input("Introduce la cantidad del producto: "))
            
            # Si la cantidad es mayor a 0, terminamos este bucle
            if cantidad > 0:
                break

            # Sino informamos que no ha introducido un valor correcto
            else:
                raise DatoInvalidoError("\33[31mIntroduce una cantidad válida.\33[0m\n")
            
        except DatoInvalidoError as error:
            print(error)
        except Exception:
            print("\33[31mIntroduce una cantidad válida.\33[0m\n")

    while True:
        try:

            # Solicitamos al usuario el precio del nuevo producto
            precio = float(input("Introduce el precio del producto: "))

            # Si el precio es mayor a 0 terminamos el bucle
            if precio > 0:
                break

            # Sino informamos al usuario de su error
            else:
                raise DatoInvalidoError("\33[31mIntroduce un precio válido.\33[0m\n")
            
        except DatoInvalidoError as error:
            print(error)
        except Exception:
            print("\33[31mIntroduce un precio válido.\33[0m\n")

    # Una vez tenemos todos los datos, los introducimos en el diccionario e informamos al usuario
    productos[nombre] = {'cantidad':cantidad, 'precio':precio}
    print("\n\33[32mProducto añadido correctamente a la base de datos.\33[0m")

def eliminar():
    """
    Se le solicita al usuario un nombre de producto y luego una confirmación para eliminarlo.
    """

    while True:
        try:

            # Usamos esta variable para controlar si el producto existe
            existe = False

            # Solicitamos al usuario el producto que desea eliminar
            nombre = input(f"Escriba el nombre del producto que quiere eliminar: ")

            # Variable donde almacenaremos el nombre real del producto en nuestro diccionario
            nombre_producto = ""

            # Comprobamos si existe el producto
            for producto in productos.keys():

                # Si es así, guardamos el nombre del producto y salimos del bucle
                if nombre.lower() == producto.lower():
                    existe = True
                    nombre_producto = producto
                    break

            # Sino existe lo indicamos por pantalla
            if not existe:
                raise ProductoNoExisteError("\33[31mEse producto no existe en la base de datos. Introduce otro.\33[0m\n")
            
            break
        except ProductoNoExisteError as error:
            print(error)
        except Exception:
            print("\33[31mEse producto no existe en la base de datos. Introduce otro.\33[0m\n")

    while True:
        try:

            # Solicitamos una confirmación al usuario, para evitar borrados por error
            entrada = input(f"Seguro que desea eliminar el producto '{nombre_producto}'?: Escriba 'Si' o 'No': ")

            # Si está conforme borramos el producto, lo indicamos por pantalla y salimos del bucle
            if entrada.lower() == "si":
                del productos[nombre_producto]
                print(f"\n\33[32mSe ha borrado exitosamente el producto: {nombre_producto}\33[0m")
                break

            # Si no está conforme, salimos del bucle sin realizar ningún cambio
            elif entrada.lower() == "no":
                break

            # Si introduce algo no válido, lo indicamos
            else:
                raise DatoInvalidoError("\33[31mNo se ha introducido una confirmación válida. Prueba de nuevo.\33[0m\n")
            
        except DatoInvalidoError as error:
            print(error)
        except Exception as error:
            print(error)

def vender():
    """
    Se le solicitará al usuario que productos quiere comprar y luego se le devolverá el importe total
    """
    
    # Variable donde almacenamos el importe total
    total = 0

    # Variable donde almacenamos la salida del programa
    salida = None


    while salida != "0":
        while True:
            try:

                # Mostramos el listado de productos, cantidades disponibles y precio.
                consultar()

                # Variable para controlar si existe el producto introducido o no
                existe = False

                # Solicitamos al usuario el producto a vender
                nombre = input("Introduce el nombre del producto que quieres vender: ")

                # Variable para almacenar el nombre real en nuestro diccionario
                nombre_producto =""

                # Comprobamos si el producto existe, si es así lo guardamos y salimos del bucle
                for producto in productos:
                    if nombre.lower() == producto.lower():
                        existe = True
                        nombre_producto = producto
                        break
                
                # Si no existe lo indicamos por pantalla
                if not existe:
                    raise ProductoNoExisteError ("\33[31mEse producto no existe en la base de datos. Introduce otro.\33[0m\n")
                
                # Salimos del bucle
                break

            except ProductoNoExisteError as error:
                print(error)
            except Exception:
                print("\33[31mEse producto no existe en la base de datos. Introduce otro.\33[0m\n")

        while True:
            try:

                # Almacenamos la cantidad disponible del producto seleccionado
                cantidad_valida = productos[nombre_producto]['cantidad']

                # Solicitamos al usuario la cantidad que desea vender
                cantidad = int(input(f"Introduce la cantidad a vender de {nombre_producto}, quedan {cantidad_valida} uds: "))

                # Si la cantidad no es válida lo indicamos
                if cantidad <= 0 or cantidad > cantidad_valida:
                    raise StockInsuficienteError("\33[31mIntroduce una cantidad válida.\33[0m\n")

                # Reducimos el stock del producto
                productos[nombre_producto]['cantidad'] -= cantidad

                # Aumentamos el importe total
                total += productos[nombre_producto]['precio'] * cantidad
                break

            except StockInsuficienteError as error:
                print(error)
            except Exception:
                print("\33[31mIntroduce una cantidad válida.\33[0m\n")

        # Preguntamos si desea vender más productos o ya está.
        salida = input("¿Quieres vender otro producto? (Pulsa '0' para terminar la venta o cualquier otra cosa para continuar): ")
    print(f"\n\33[32mSu factura total tiene un importe de: {total}€\33[0m\n")

# Mostramos mensaje de bienvenida
print("Bienvenido a la tienda:")

# Bucle para controlar el menú
while True:
    try:
        entrada = input(f"Seleccione una opción: {"  -  ".join(f"{valor}. {opcion}" for valor, opcion in opciones.items())}: ")

        if int(entrada) in opciones:
            if entrada == "5":
                break
            elif entrada == "1":
                consultar()
            elif entrada == "2":
                agregar()
            elif entrada == "3":
                eliminar()
            elif entrada == "4":
                vender()
        else:
            raise DatoInvalidoError ("\33[31mIntroduce una opción válida. Pruebe de nuevo\33[0m\n")
    except ValueError:
        print("\33[31mIntroduce una opción válida. Pruebe de nuevo\33[0m\n")
    except DatoInvalidoError as error:
        print(error)
    except Exception as error:
        print(error)

print("Programa finalizado.")