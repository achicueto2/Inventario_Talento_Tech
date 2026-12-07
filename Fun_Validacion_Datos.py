import Funciones_SQL


def agregar_nombre():
    """
    Solicita y valida el nombre del producto.
    Permite hasta 3 intentos y acepta 'salir' para cancelar.

    Returns:
        str: Nombre validado.
        None: Si cancela o agota los intentos.
    """
    intentos_nombre = 0    

    while intentos_nombre < 3:
        nombre = input("Nombre del producto: ").lower().strip()

        if nombre == "salir":
            print("Saliste del programa")
            return None

        if nombre == "" or not any(letra.isalpha() for letra in nombre):
            intentos_nombre += 1

            if intentos_nombre == 3:
                print("Error, intentelo mas tarde")
                return None

            print("Intenta de nuevo")

        else:
            return nombre

    print("Error, intentelo mas tarde")
    return None


def agregar_descripcion():
    """
    Solicita al usuario una descripcion breve del producto.
    El campo es opcional y permite ingresar 'salir' para cancelar la operacion.

    Returns:
        str: Descripcion en minusculas y sin espacios al inicio o al final.
        None: Si el usuario cancela la operacion.
    """

    descripcion = input("(Opcional) Ingrese una breve descripcion del producto: ").lower().strip()

    if descripcion == "salir":
        print("Saliste del programa")
        return None

    else:
        return descripcion


def agregar_cantidad():
    """
        Solicita la cantidad de unidades disponibles en stock.
        Valida que el ingreso sea un numero entero mayor a cero.
        Permite hasta 3 intentos.

        Returns:
            int: Cantidad ingresada.
            None: Si agota los 3 intentos.
    """
    intentos_cantidad = 0 

    while intentos_cantidad < 3:
        try:
            cantidad = int(input("Numeros en stock: ").strip())

            if cantidad < 0:
                intentos_cantidad += 1

                if intentos_cantidad == 3:
                    print("Error, intentelo mas tarde")
                    return None

                print("Intenta de nuevo")

            else:
                return cantidad
        except ValueError:
            intentos_cantidad += 1

            if intentos_cantidad == 3:
                print("Error, intentelo mas tarde")
                return None

            print("Valor no valido, intente de nuevo")


def agregar_precio():
    """
        Solicita el precio del producto.
        Valida que el ingreso sea un numero mayor a cero.
        Permite hasta 3 intentos.

        Returns:
            float: Precio ingresado.
            None: Si agota los 3 intentos.
    """
    intentos_precios = 0 

    while intentos_precios < 3:
        try:
            precio = float(input("Precio del producto: ").strip())

            if precio < 0:
                intentos_precios += 1

                if intentos_precios == 3:
                    print("Error, intentelo mas tarde")
                    return None

                print("Intenta de nuevo")

            else:
                return precio

        except ValueError:
            intentos_precios += 1

            if intentos_precios == 3:
                print("Error, intentelo mas tarde")
                return None

            print("Valor no valido, intente de nuevo")


def agregar_categoria():
    """
        Solicita la categoria del producto.
        Valida que no este vacia y contenga al menos un caracter alfanumerico.
        Acepta 'salir' para cancelar la operacion y permite hasta 3 intentos.

        Returns:
            str: Categoria en minusculas y sin espacios al inicio o al final.
            None: Si cancela o agota los 3 intentos.
    """
    intentos_categoria = 0    

    while intentos_categoria < 3:
        categoria = input("Cual es su categoria: ").lower().strip()

        if categoria == "salir":
            print("Saliste del programa")
            return None

        if categoria == "" or not any(letra.isalnum() for letra in categoria):
            intentos_categoria += 1
            
            if intentos_categoria == 3:
                print("Error, intentelo mas tarde")
                return None

            print("Intenta de nuevo")

        else:
            return categoria

    print("Error, intentelo mas tarde")
    return None


def ver_lista_completa():
    """
    Obtiene y muestra la lista completa de productos registrados,
    incluyendo todos sus datos.
    """
    producto = Funciones_SQL.ver_lista_completa()

    if not producto:
        print("No hay productos registrados")
        return
    
    for lista in producto:
        print(f"""
        id: {lista[0]}
        nombre: {lista[1]}
        descripcion: {lista[2]}
        cantidad: {lista[3]}
        precio: {lista[4]}
        categoria: {lista[5]}
        """)


def verificar_id(mensaje):
    """
    Solicita y valida el id del producto.

    Returns:
        int: Id ingresado si es un numero entero mayor a cero.
        None: Si el ingreso no es valido.
    """
    try:
        id_producto = int(input(mensaje))

        if id_producto <= 0:
            print("El id debe ser mayor a cero")
            return None

        return id_producto

    except ValueError:
        print("Debe ingresar un numero entero")
        return None


def verificar_producto(mensaje):
    """
    Solicita y verifica que el id corresponda a un producto existente.
    Permite hasta 3 intentos.

    Returns:
        int: Id del producto encontrado.
        None: Si se agotan los 3 intentos.
    """
    intentos = 0

    while intentos < 3:

        id_producto = verificar_id(mensaje)

        if id_producto is None:
            intentos += 1
            continue

        producto = Funciones_SQL.buscar_producto(id_producto)

        if producto is None:
            intentos += 1
            
            if intentos < 3:
                print("El producto no existe, intente nuevamente")
            
            continue

        return id_producto

    print("Error, intentelo mas tarde")
    return None


def menu_de_edicion():
    """
    Muestra las opciones de campos disponibles para editar un producto.
    """
    print("1. Nombre: ")
    print("2. Descripcion: ")
    print("3. Cantidad: ")
    print("4. Precio: ")
    print("5. Categoria: ")
 

def verificar_edicion():
    """
    Permite seleccionar el campo del producto que se desea editar.
    Solicita el nuevo dato correspondiente.

    Returns:
        tuple: Campo seleccionado y nuevo dato ingresado.
        (None, None): Si la opcion no es valida o se cancela la operacion.
    """
    menu_de_edicion()
    opcion = input("Ingrese la opcion que quiera cambiar: ")
    
    match opcion:
        case "1":
            campo = "nombre"
            nuevo_dato = agregar_nombre()

        case "2":
            campo = "descripcion"
            nuevo_dato = agregar_descripcion()

        case "3":
            campo = "cantidad"
            nuevo_dato = agregar_cantidad()
            

        case "4":
            campo = "precio"
            nuevo_dato = agregar_precio()

        case "5":
            campo = "categoria"
            nuevo_dato = agregar_categoria()

        case _:
            print("Opcion no valida")
            return None, None

    if nuevo_dato is None:
        return None, None

    return campo, nuevo_dato


def confirmar_eliminacion():
    """
    Solicita confirmacion antes de eliminar un producto.

    Returns:
        bool: True si confirma la eliminacion, False si la cancela.
    """
    confirmacion = input("Esta seguro de que desea eliminar el producto? (si/no): ").lower().strip()

    if confirmacion == "si":
        return True

    else:
        print("Eliminacion cancelada")
        return False


def verificar_limite_stock():
    """
        Solicita y valida el limite de stock.
        Verifica que sea un numero entero mayor o igual a cero.

        Returns:
            int: Limite de stock ingresado.
            None: Si el ingreso no es valido.
    """
    try:
        limite = int(input("Ingrese el limite de stock: "))

        if limite < 0:
            print("El limite no puede ser negativo")
            return None

        return limite

    except ValueError:
        print("Debe ingresar un numero entero")
        return None


def mostrar_reporte_stock():
    """
        Solicita un limite de stock y muestra los productos
        cuya cantidad disponible se encuentra por debajo del mismo.
        No devuelve ningun valor.
    """
    limite = verificar_limite_stock()

    if limite is None:
        return

    productos = Funciones_SQL.reporte_stock_bajo(limite)

    if not productos:
        print("No hay productos con stock bajo")
        return

    print("\nReporte de stock bajo")

    for producto in productos:
        print(f"""
        ID: {producto[0]}
        Nombre: {producto[1]}
        Descripcion: {producto[2]}
        Cantidad: {producto[3]}
        Precio: {producto[4]}
        Categoria: {producto[5]}
        """)