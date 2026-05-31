import sqlite3
from colorama import init, Fore
init(autoreset=True)


def actualizar_productos():

    conexion=sqlite3.connect("inventario.db")
    cursor = conexion.cursor()

    # Actualizacion de datos
    busqueda_producto=input("Ingrese por favor el nombre del producto que decea actualizar: ").lower()
    print(Fore.YELLOW + "... buscanco")
    print(Fore.YELLOW + "... buscando")

    # Se verifica si el producto esta en la base de datos
    print(Fore.BLUE + "Se encontraron las siguientes coincidencias: ")

    cursor.execute("SELECT * FROM productos where NOMBRE = ?", (busqueda_producto,))
    productos = cursor.fetchall()

    if len(productos)==0:
        print(Fore.RED +f"No existen productos con ese nombre: '{busqueda_producto}'")
        conexion.close()
        return
    
    # Se muestran los productos encontrados 
    for producto in productos:
        print(Fore.CYAN + f"ID:{producto[0]} | Nombre: {producto[1]} | Descripción: {producto[2]} | Categoría: {producto[3]} | Cantidad: {producto[4]} | Precio: ${producto[5]:.2f}")
   
   
    # Se pide un nuevo nombre para realizar el UPDATE
    id_producto_buscado=input("Ingrese el ID del productos que desea actualiza: ")
    nuevoNombre = input("Ingrese el nuevo nombre del producto: ").lower()

    cursor.execute("UPDATE productos SET NOMBRE = ? where ID = ?", (nuevoNombre,id_producto_buscado,))
    conexion.commit()

    print(Fore.GREEN + f"El producto con ID {id_producto_buscado} se ha actualizado correctamente.")
    

    conexion.close()


        

    