import sqlite3

# creando conexion con el archivo 

def conectar():
    """
    Establece la conexion con la base de datos inventario.db.

    Returns:
        sqlite3.Connection: Conexion a la base de datos.
    """
    conexion = sqlite3.connect("inventario.db")
    return conexion


def crear_tabla():
    """
    Crea la tabla Productos en la base de datos si no existe.
    Define los campos y sus respectivos tipos de datos.
    """
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Productos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        descripcion TEXT,
        cantidad INTEGER NOT NULL,
        precio REAL NOT NULL,
        categoria TEXT NOT NULL)
    """)

    conexion.commit()
    conexion.close()


def registrar_producto(nombre, descripcion, cantidad, precio, categoria):
    """
    Registra un nuevo producto en la tabla Productos
    con los datos proporcionados.
    Gestiona posibles errores durante la operacion.
    """
    conexion = None

    try:
        conexion = conectar()
        cursor = conexion.cursor()

        cursor.execute("""
            INSERT INTO Productos (nombre, descripcion, cantidad, precio, categoria)
            VALUES (?,?,?,?,?)
            """,(nombre, descripcion, cantidad, precio, categoria))
    
        conexion.commit()
        print("producto registrado")

    except sqlite3.Error as error:
        print(error)

    finally:
        if conexion is not None:
            conexion.close()


def buscar_producto(id_producto):
    """
    Busca un producto en la base de datos mediante su id.

    Returns:
        tuple: Datos del producto encontrado.
        None: Si no existe un producto con ese id.
    """
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT id, nombre, descripcion, cantidad, precio, categoria
        FROM Productos
        WHERE id = ?
    """,(id_producto,))

    producto = cursor.fetchone()
    conexion.close()

    return producto


def ver_lista_completa():
    """
    Obtiene la lista completa de productos registrados ordenados por id.

    Returns:
        list: Lista con los datos de todos los productos.
    """
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT id, nombre, descripcion, cantidad, precio, categoria
        FROM Productos
        ORDER BY id
    """)

    producto = cursor.fetchall()
    conexion.close()

    return producto


def editar_producto(id, campo, nuevo_dato):
    """
    Edita un campo especifico de un producto segun su id.
    Confirma si la actualizacion se realizo correctamente.
    """
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute(f"""
        UPDATE Productos 
        SET {campo} = ?
        WHERE id = ?
        """,(nuevo_dato, id))
    
    conexion.commit()

    if cursor.rowcount > 0:
        print("El producto se actualizo con exito")
    else:
        print("No se encontro ningun producto con ese id")

    conexion.close()


def eliminar_producto(id):
    """
    Elimina un producto de la base de datos mediante su ID.
    Gestiona posibles errores durante la operacion.
    """
    conexion = None

    try:
        conexion = conectar()
        cursor = conexion.cursor()
    
        cursor.execute("""
            DELETE FROM Productos
            WHERE id = ?
        """,(id,))
        
        conexion.commit()

        if cursor.rowcount > 0:
            print("el producto ha sido eliminado")
        else:
            print("el producto no hay sido encontrado")
    
    except sqlite3.Error as error:
         print(error)
    finally:
        if conexion is not None:
            conexion.close()


def reporte_stock_bajo(limite):
    """
        Obtiene los productos cuya cantidad en stock es menor o igual al limite indicado.

        Returns:
            list: Lista de productos que cumplen con el limite de stock.
    """
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT id, nombre, descripcion, cantidad, precio, categoria
        FROM Productos
        WHERE cantidad <= ?
        ORDER BY cantidad ASC
    """, (limite,))

    productos = cursor.fetchall()

    conexion.close()

    return productos
