import baseDatos
import menu
import agregarProductos
import mostrarProductos
import actualizarProducto
import eliminarProducto
import buscarproducto
import reportarCantidad

from colorama import init, Fore
init(autoreset=True)

baseDatos.crear_base_datos()

while True:
    opcion=menu.menu()

    match opcion:
        case "1":
            agregarProductos.agregar_productos()
        case "2":
            mostrarProductos.mostrar_productos()
        case "3":
            actualizarProducto.actualizar_productos()
        case "4":
            eliminarProducto.eliminar_productos()
        case "5":
            buscarproducto.buscar_productos()
        case "6":
            reportarCantidad.reportar_cantidad()
        case "7":
            print(Fore.CYAN + "Gracias por usar el sistema.Hasta Pronto".upper())
            break
        case _:
            print(Fore.RED + "La opcione elegida no es valida. Por favor elija alguna opcion de la lista".upper()) 


    
    
