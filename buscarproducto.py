import sqlite3
from colorama import init, Fore
init(autoreset=True)

def buscar_productos():
    conexion=sqlite3.connect("inventario.db")
    cursor = conexion.cursor()

    buscarProducto=input(" * Ingrese por favor el ID del producto que decea buscar: ")
    print(Fore.YELLOW + "... buscando")

    cursor.execute("SELECT * FROM productos where ID = ?", (buscarProducto,))
    producto = cursor.fetchone()

    if producto is None:
        print(Fore.RED + f"No se encontro algun productos con el ID '{buscarProducto}'.")
        conexion.close()
        return
    
    print(Fore.GREEN + "Producto encontrado:\n")
    
    print(Fore.GREEN +f"Nombre: {producto[1]} | Descripción: {producto[2]} | Categoría: {producto[3]} | Cantidad: {producto[4]} | Precio: ${producto[5]:.2f}")
            
    conexion.close()
    