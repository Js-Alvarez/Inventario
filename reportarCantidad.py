import sqlite3
from colorama import init, Fore
init(autoreset=True)

def reportar_cantidad():
    conexion=sqlite3.connect("inventario.db")
    cursor = conexion.cursor()

    cantidadStock=input(" * Ingrese por favor la cantidad : ")
    cantidadStock=int(cantidadStock)

    print(Fore.YELLOW + "... buscanco")
    print(Fore.YELLOW + "... buscando")

    cursor.execute("SELECT * FROM productos where CANTIDAD = ?", (cantidadStock,))
    productos = cursor.fetchall()

    if cantidadStock == 0:
        print(Fore.RED + f"No existen productos con esa cantidad: '{cantidadStock}'.")
        conexion.close()
        return
    
    print(Fore.GREEN + "\n Los productos encontrados fueron:\n")

    for producto in productos:
        print(
            Fore.GREEN +f"Nombre: {producto[1]} | Descripción: {producto[2]} | Categoría: {producto[3]} | Cantidad: {producto[4]} | Precio: ${producto[5]:.2f}")

    conexion.close()