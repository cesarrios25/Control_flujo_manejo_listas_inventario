# Historia de usuario - Semana 2
# Control de flujo y manejo de listas en el inventario
 
# Objetivo de la Historia de usuario
# Gestionar varios productos en el inventario mediante un menú interactivo.
# Organizar registros, validar datos y obtener estadísticas básicas de forma sencilla.
# Aplicar estructuras condicionales (if/elif/else) y bucles (while y for) en Python, 
# utilizando listas y diccionarios para almacenar productos, validar entradas y calcular estadísticas del inventario.
 
# Descripción de las tareas

# ----- TASK 1 -----
# 1. Validación de datos con condicionales:
# Crea un menú que pregunte al usuario qué acción desea realizar:
# Agregar producto
# Mostrar inventario
# Calcular estadísticas
# Salir
# Usa condicionales if, elif y else para procesar la opción elegida.
# Si el usuario ingresa una opción inválida, muestra un mensaje de error y pide nuevamente la entrada.

# ----- TASK 2 -----
# 2. Implementar un bucle para múltiples registros:
# Envuelve el menú en un bucle while que continúe ejecutándose hasta que el usuario elija salir.
# Permite agregar varios productos seguidos (nombre, precio y cantidad).
# Cada producto debe almacenarse como un diccionario dentro de una lista llamada inventario.
# producto = {"nombre": "Lápiz", "precio": 500, "cantidad": 3}
# inventario.append(producto)

# ----- TASK 3 -----
# 3. Mostrar todos los productos del inventario:
# Implementa una opción en el menú que recorra el inventario con un bucle for.
# Muestra todos los productos en un formato claro:
# Producto: Lápiz | Precio: 500 | Cantidad: 3
# Si el inventario está vacío, muestra un mensaje que lo indique.

# ----- TASK 4 -----
# 4. Calcular estadísticas básicas:
# Implementa en el menú una opción para calcular:
# El valor total del inventario (sumatoria de precio × cantidad).
# La cantidad total de productos registrados.
# Muestra los resultados usando print() de manera clara.

# ----- TASK 5 -----
# 5. Documentación y limpieza del código:
# Comenta el código explicando la funcionalidad de cada sección (menú, bucle, validación, estadísticas).
# Estructura el código en funciones simples:
# agregar_producto()
# mostrar_inventario()
# calcular_estadisticas()
# Deja un comentario final resumiendo el objetivo de la semana.
 
# Criterios de aceptación
# El sistema debe mostrar siempre el menú principal hasta que el usuario seleccione salir.
# Los productos deben almacenarse en una lista de diccionarios.
# El menú debe manejar opciones inválidas sin cerrar el programa.
# Se debe calcular y mostrar correctamente el valor total del inventario y el número total de productos.
# El código debe estar modularizado en funciones, comentado y legible.


# --------------- EJERCICIO CON WHILE, IF, EILIF, ELSE ---------------
# inventario = []

# cicloOpcionMenu = True
# while cicloOpcionMenu: 
#     print("\n---- MENU INVENTARIO ----\n")
#     print("1. Agregar producto")
#     print("2. Mostrar inventario")
#     print("3. Calcular estadisticas")
#     print("4. Salir\n")

#     opcionMenu = input("Ingrese su opcion: ")

#     if not opcionMenu.strip().isdigit():
#         print("Error, ingrese un valor correcto")
#         continue
#     opcionMenu = int(opcionMenu)

#     if opcionMenu == 1:
        
#         cicloRegistros = True
#         while cicloRegistros:
            
#             productoNombre = input("Ingrese el producto a guardar: ").lower()
            
#             precioProducto = input("Ingrese el precio del producto: ")
#             if not precioProducto.strip().isdigit():
#                 print("Error, ingrese un valor correcto")
#                 continue
#             precioProducto = float(precioProducto)
            
#             cantidadProducto = input("Ingrese la cantidad del producto: ")
#             if not cantidadProducto.strip().isdigit():
#                 print("Error, ingrese un valor correcto")
#                 continue
#             cantidadProducto = int(cantidadProducto)
            
#             producto = {
#                             "Nombre": productoNombre,
#                             "Precio": precioProducto,
#                             "Cantidad": cantidadProducto
#                         }
#             inventario.append(producto)
#             print("Producto agregado ocrrectamente")
            
#             preguntaUsuario = input("Deseas seguir agregando mas productos? si /no: ").lower()
            
#             if preguntaUsuario == "si":
#                 print("Continua")
#             else:
#                 print("volviendo al menu principal")
#                 cicloRegistros = False
            
        
#     elif opcionMenu == 2:
#         print("---- INVENTARIO ACTUAL ----")
        
#         if len(inventario) == 0:
#             print("Aun no tienes productos guardados")
#         else:
#             for indice, producto in enumerate(inventario, start=1):
#                 print(f"\n--- Producto # {indice} ---")
#                 print(f"Nombre: {producto['Nombre']}")
#                 print(f"Precio: {producto['Precio']}")
#                 print(f"Cantidad: {producto['Cantidad']}")

#     elif opcionMenu == 3:
        
#         print("---- INFORMACION ----")
        
#         if len(inventario) == 0:
#             print("No hay valores por mostrar, ingresa productos")
#             continue
        
#         valorTotalInventario = 0
#         cantidadTotalProductos = 0
        
#         for producto in inventario:

#             precio = producto["Precio"]
#             cantidad = producto["Cantidad"]
            
#             valorTotalInventario += precio * cantidad
#             cantidadTotalProductos += cantidad
        
#         print(f"El valor total de los productos es: {valorTotalInventario}")
#         print(f"La cantidad todad de productos es: {cantidadTotalProductos}")
        
#     elif opcionMenu == 4:
#         print("Saliendo del programa")
#         break
#     else:
#         print("Ingrese un valor correcto")
        
        
# --------------- EJERCICIO CON FUNCIONES ---------------

inventario = []

def menu():
    print("\n---- MENU INVENTARIO ----\n")
    print("1. Agregar producto")
    print("2. Mostrar inventario")
    print("3. Calcular estadisticas")
    print("4. Salir\n")

    opcionMenu = input("Ingrese su opcion: ")

    if not opcionMenu.isdigit():
        print("Error, ingrese un valor correcto")
        return None
    return opcionMenu  


def agregarProducto():

    cicloRegistros = True
    while cicloRegistros:
        productoNombre = input("Ingrese el producto a guardar: ").lower()

        precioProducto = input("Ingrese el precio del producto: ")
        if not precioProducto.isdigit():
            print("Error, ingrese un precio válido")
            continue
        precioProducto = float(precioProducto)

        cantidadProducto = input("Ingrese la cantidad del producto: ")
        if not cantidadProducto.isdigit():
            print("Error, ingrese un número válido")
            continue
        cantidadProducto = int(cantidadProducto)

        producto = {
            "Nombre": productoNombre,
            "Precio": precioProducto,
            "Cantidad": cantidadProducto
        }

        inventario.append(producto)
        print("\033[33mProducto agregado correctamente\033[0m\n")

        preguntaUsuario = input("Deseas seguir agregando más productos? si/no: ").lower()

        if preguntaUsuario == "si":
            print("\nContinua agregando productos\n")
        else:
            print("volviendo al menu principal")
            cicloRegistros = False


def mostrarInventario():
    print("\n---- INVENTARIO ----")
    
    if len(inventario) == 0:
        print("No hay productos registrados")
    else:
        for i, producto in enumerate(inventario, start=1):
            print(f"\nEl producto # {i}")
            print(f"Producto {producto['Nombre']}")
            print(f"Producto {producto['Precio']}")
            print(f"Producto {producto['Cantidad']}")

def calcularEstadistica():
    
    print("---- INFORMACION ----")
        
    if len(inventario) == 0:
        print("No hay valores por mostrar, ingresa productos")
        
    valorTotalInventario = 0
    cantidadTotalProductos = 0
        
    for producto in inventario:

        precio = producto["Precio"]
        cantidad = producto["Cantidad"]
            
        valorTotalInventario += precio * cantidad
        cantidadTotalProductos += cantidad
        
    print(f"El valor total de los productos es: {valorTotalInventario}")
    print(f"La cantidad todad de productos es: {cantidadTotalProductos}")
    
    
def salir():
    
    cicloSalir = True
    while cicloSalir:
        
        opcion = input("Seguro deseas salir del programa? si/no ").strip().lower()

        if opcion == "si":
            print("saliste")
            cicloSalir = False
        else:
            print("Volviste al menu")
            menu()

while True:
    opcion = menu()

    match opcion:
        case "1":
            agregarProducto()
        case "2":
            mostrarInventario()
        case "3":
            calcularEstadistica()
        case "4":
            salir()
            break
        case _:
            print("Ingresa un valor correcto")

            