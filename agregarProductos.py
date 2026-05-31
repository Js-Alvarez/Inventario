import validaciones 
import sqlite3
from colorama import init, Fore
init(autoreset=True)

def agregar_productos():
        
        conexion=sqlite3.connect("inventario.db")
        cursor=conexion.cursor()

        while True:
            nombre=validaciones.validacion_nombre()

            if nombre.capitalize() =="Fin":
                  break
            
            descripcion=validaciones.validacion_descripcion()
            cantidad=validaciones.validacion_cantidad()
            categoria=validaciones.validacion_categoria()
            precio=validaciones.validacion_precio()
            
            print(Fore.RED + "Excriba 'Fin' para volver al menu anterior".upper())

         # Agregar productos a la tabla
            cursor.execute('''
                INSERT INTO productos (NOMBRE, DESCRIPCION, CANTIDAD, CATEGORIA, PRECIO)
            VALUES(?,?,?,?,?)''', (nombre,descripcion,cantidad,categoria,precio)
            )
            
        conexion.commit()
        print(Fore.GREEN + "Productos agregados correctamente")

        conexion.close()
