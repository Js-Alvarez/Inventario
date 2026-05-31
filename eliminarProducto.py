import sqlite3
from colorama import init, Fore
init(autoreset=True)


def eliminar_productos():

    conexion=sqlite3.connect("inventario.db")
    cursor = conexion.cursor()

    # Se pide que producto quiere eliminarse
    productoEliminar=input("Ingrese por favor el nombre del producto que decea eliminar: ")


    # Se verifica si el producto esta en la base de datos

    cursor.execute("SELECT * FROM productos where NOMBRE = ?", (productoEliminar,))
    productos = cursor.fetchall()

    print(Fore.YELLOW + "... buscanco")
    print(Fore.YELLOW + "... buscando")
    

    if len(productos)==0:
        print(Fore.RED +f"No existen productos con ese nombre: '{productoEliminar}' para ser eliminados")
        conexion.close()
        return
    
    # Se muestran los productos encontrados 
    print(Fore.BLUE + "Se encontraron las siguientes coincidencias de productos para eliminar : ")
    for producto in productos:
        print(Fore.CYAN + f"ID:{producto[0]} | Nombre: {producto[1]} | Descripción: {producto[2]} | Categoría: {producto[3]} | Cantidad: {producto[4]} | Precio: ${producto[5]:.2f}")
   
   
   # Se procede a eliminar los producto que cioncidan en la busqueda

    cursor.execute("DELETE from productos where NOMBRE = ?", (productoEliminar,))
    conexion.commit()

    print(Fore.YELLOW + "... procesando")
    print(Fore.RED + f"Se ha eliminado todos los productos con el nombre '{productoEliminar}'")
    

    
    conexion.close()
