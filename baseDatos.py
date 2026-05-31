import sqlite3 
from colorama import init, Fore
init(autoreset=True)

def crear_base_datos():
    conexion=sqlite3.connect("inventario.db")
    print(Fore.BLUE+"conexión exitosa")

    # Creacion de la tabla productos.
    cursor = conexion.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS productos ( 
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            NOMBRE TEXT NOT NULL,
            DESCRIPCION TEXT NOT NULL,
            CANTIDAD INTEGER NOT NULL,
            CATEGORIA TEXT NOT NULL,
            PRECIO REAL NOT NULL)
    ''')
    print(Fore.BLUE+"Tabla 'productos' fue creada exitosamente")


    conexion.commit()
    conexion.close()

