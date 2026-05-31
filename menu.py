def menu():
    '''
    def menu(): Muestra las opciones disponibles del sistema que tiene el usuario para elegir y almacena en la variable "eleccion" la opcion elegida por el usuario.
    '''

    print(" ======= BIENVENIDO =======")
    print("Por favor elija una opcion: \n")

    
    eleccion=input(
        "1. Agregar producto.\n"
        "2. Mostrar la lista de productos.\n"
        "3. Actualizar datos de producto.\n"
        "4. Eliminar prducto.\n"
        "5. Busqueda de producto.\n"
        "6. Reporte stock producto.\n"
        "7. SALIR\n -> ")
    
    return eleccion




