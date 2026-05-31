from colorama import init, Fore
init(autoreset=True)


def validacion_nombre(): 
        '''
        validacion_nombre(): Tine como objetivo validar que el usuario no ingrese un nombre vacio.
        ''' 
        nombre = input("* Ingrese el nombre del nuevo producto, por favor: ")    
            
        while nombre == "":
            nombre=input(Fore.RED + "* ¡ El nombre no puede estar vacio !. Por favor ingrese un nombre valido: ").capitalize()

        return nombre

def validacion_descripcion():  
        '''
        validacion_nombre(): Tine como objetivo validar que el usuario no ingrese un nombre vacio.
        '''

        descripcion = input("* Ingrese una breve descripcion  del nuevo producto, por favor: ")    
            
        while descripcion == "":
            descripcion=input(Fore.RED + "* ¡ La descripcion no puede estar vacio !. Por favor ingrese una nueva descripcion: ").capitalize()

        return descripcion


def validacion_categoria():
            '''
            validacion_categoria(): Tine como objetivo validar que el usuario no ingrese una categoria vacia.
            '''
            categoria=input("* Por favor ingrese a que categoria pertenece el nuevo producto: ") 
            
            while categoria == "":
                categoria=input(Fore.RED + "* ¡ La categoria ingresada no puede estar vacia !. Por favor ingrese un nombre valido: ").capitalize()
    
            return categoria
        

def validacion_cantidad():
    '''
    validacion_cantidad(): Tine como objetivo validar que el usuario no ingrese una cantidad incorrecta como por ejemplo 0 o valores negativos.
    '''

    cantidad=input("Ingrese la cantidad: ")

    while not cantidad.isdigit() or int(cantidad) <= 0:
            print(Fore.RED + "La cantidad ingresado no puede ser menor o igual a 0")
            cantidad=input(Fore.GREEN+"Ingrese la cantidad del nuevo producto: ")
            
    return int(cantidad)


def validacion_precio():
    '''
    validacion_precio(): Tine como objetivo validar que el usuario no ingrese un pecio incorrecto como por ejemplo $0 o valores negativos.
    '''

    precio=input("Ingrese el precio del nuevo producto: $ ")

    while  int(precio) <= 0:
            print(Fore.RED + "El precio ingresado no puede ser menor o igual a $0")
            precio=input(Fore.GREEN+"Ingrese el precio del nuevo producto: $")
    return float(precio)                

 


    