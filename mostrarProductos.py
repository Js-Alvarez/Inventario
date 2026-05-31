import sqlite3
from colorama import init, Fore
init(autoreset=True)


def mostrar_productos():
    conexion=sqlite3.connect("inventario.db")
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM productos")
    productos = cursor.fetchall()

    if len(productos)==0:
        print(Fore.RED +"No existen productos agregados por el momento")
    else:
        print(Fore.CYAN + "Usted ha ingresado:".upper())
        for producto in productos:
            print(Fore.CYAN + f"ID:{producto[0]} | Nombre: {producto[1]} | Descripción: {producto[2]} | Categoría: {producto[3]} | Cantidad: {producto[4]} | Precio: ${producto[5]}")

    conexion.close()
            

