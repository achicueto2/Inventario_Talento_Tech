#Entrega Final Proyecto
#Nombre y Apellido: Angeles Maria Cueto

# Importacion de modulos y funciones necesarias
import Funciones_SQL
import Fun_Validacion_Datos


# Inicializacion de la base de datos
Funciones_SQL.crear_tabla()


# Muestra las opciones disponibles del programa
def mostrar_menu():
    print("1. Agregar producto")
    print("2. Buscar producto")
    print("3. Ver lista de productos completa")
    print("4. Editar producto")
    print("5. Eliminar producto")
    print("6. Reporte de stock bajo")
    print("7. Salir")


# Bucle principal del programa
while True: 
    mostrar_menu()
    opcion = input("Ingrese una opcion: ")

    match opcion:

        # 1. Registrar un nuevo producto
        case "1":

            # Solicita y valida el nombre del producto
            nombre = Fun_Validacion_Datos.agregar_nombre()
            if nombre == None:
                continue

            # Solicita y valida la descripcion del producto
            descripcion = Fun_Validacion_Datos.agregar_descripcion()
            if descripcion == None: 
                continue

            # Solicita y valida la cantidad del producto
            cantidad = Fun_Validacion_Datos.agregar_cantidad()
            if cantidad == None: 
                continue

            # Solicita y valida el precio del producto
            precio = Fun_Validacion_Datos.agregar_precio()
            if precio == None: 
                continue

            # Solicita y valida la categoria del producto
            categoria = Fun_Validacion_Datos.agregar_categoria()
            if categoria == None:
                continue


            # Registra el producto en la base de datos
            Funciones_SQL.registrar_producto(nombre, descripcion, cantidad, precio, categoria)


        # 2. Buscar un producto por su id
        case "2":

            id_producto = Fun_Validacion_Datos.verificar_id("Ingrese el id del producto que quiere buscar: ")

            if id_producto is None:
                continue

            producto = Funciones_SQL.buscar_producto(id_producto)

            if producto:
                print(producto)
            else:
                print("Producto no existente")




        # 3. Mostrar todos los productos registrados
        case "3":

            Fun_Validacion_Datos.ver_lista_completa()


        # 4. Edita los datos de un producto
        case "4":

            # Verifica que el producto exista
            id_producto = Fun_Validacion_Datos.verificar_producto("Ingrese el id del producto que quiere editar: ")

            if id_producto is None:
               continue

            # Selecciona el campo y solicita el nuevo dato
            campo, nuevo_dato = Fun_Validacion_Datos.verificar_edicion()

            if campo is None:
                continue

            # Actualiza el producto en la base de datos
            Funciones_SQL.editar_producto(id_producto, campo, nuevo_dato)


        # 5. Eliminar un producto
        case "5":

            # Verifica que el producto exista
            id_producto = Fun_Validacion_Datos.verificar_producto("Ingrese el id del producto que quiere eliminar: ")

            if id_producto is None:
                continue

            # Solicita confirmacion antes de eliminar
            confirmar = Fun_Validacion_Datos.confirmar_eliminacion()

            if confirmar:
               Funciones_SQL.eliminar_producto(id_producto)


        # 6. Generar un reporte de stock bajo
        case "6":
             
             Fun_Validacion_Datos.mostrar_reporte_stock()


        # 7. Finaliza el programa
        case "7":
            print("Saliste del programa")
            break


        # Control de opciones invalidas
        case _:
            print("Opcion no valida, intenta de nuevo")
            continue

