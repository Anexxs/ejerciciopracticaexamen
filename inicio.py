biblioteca_libros = {}

def menu_principal():
    print("1-Agregar un libro")
    print ("2-Listar inventario")
    print ("3-Retirar/devolver un libro")
    print ("4-Eliminar Libro")
    print ("5-Consultar por autor")
    print ("6-Salir")

def validarAño(añoAValidar):
    try:
        año = int(añoAValidar)
        if año >= 2027 or año <= 0:
            return 2
        else: 
            return 0
    except ValueError:
        return 2

def agregar(biblioteca_libros):
    error = 0
    libro_a_agregar = input ("Ingrese el ISBN del libro a agregar: ")
    if len(biblioteca_libros) >= 1:
        if libro_a_agregar in biblioteca_libros:
            error = 1
    if error == 0:
        titulo_libro = input("Ingrese el titulo del libro: ")
        Autor = input("Ingrese el autor del libro: ")
        año_sin_validar = input("Ingrese el año del libro: ")
        error = validarAño(año_sin_validar)
        if error == 0:
            añovalidado = int(año_sin_validar)
        
        lista = [titulo_libro, Autor, añovalidado, "Disponible"]
        biblioteca_libros[libro_a_agregar] = lista
    elif error != 0:
        print("Ocurrio un error durante la carga")
        if error == 1:
            print ("ISBN ya existia en biblioteca")
        else:
            print("Año no valido")


def listar(biblioteca_libros):
    if not biblioteca_libros:
        print("La biblioteca está vacía.")
    else:
        print("\n--- INVENTARIO ---")
        for isbn in biblioteca_libros:
            titulo_a_mostrar = biblioteca_libros[isbn][0]
            autor_a_mostrar = biblioteca_libros[isbn][1]
            año_a_mostrar = biblioteca_libros[isbn][2]
            estado_a_mostrar = biblioteca_libros[isbn][3]
            print(f"ISBN: {isbn} | Titulo: {titulo_a_mostrar} | Autor: {autor_a_mostrar} | Año: {año_a_mostrar} | Estado: {estado_a_mostrar}")

def CambiarEstado(biblioteca_libros):
    isbnaconsultar = input("Ingresa el isbn a consultar: ")
    if isbnaconsultar in biblioteca_libros:
        if biblioteca_libros[isbnaconsultar][3] == 'Disponible':
            biblioteca_libros[isbnaconsultar][3] = 'Prestado'
            print ("el libro fue prestado")
        else:
            biblioteca_libros[isbnaconsultar][3] = 'Disponible'
            print ("EL libro fue devuelto")
    else:
        print("No existe ISBN")

def eliminar(biblioteca_libros):
    isbnaconsultar = input("Ingresa el isbn a consultar: ")
    if isbnaconsultar in biblioteca_libros:
        biblioteca_libros.pop(isbnaconsultar)
        print ("Libro ELiminado")
    else:
        print ("EL libro no existe")

def buscarAutor(biblioteca_libros):
    libro_de_autor = 0
    autoraBuscar = input("Ingrese el autor a buscar: ").lower()
    for libro in biblioteca_libros:
        if biblioteca_libros[libro][1].lower() == autoraBuscar:
            print(f'El libro: {biblioteca_libros[libro][0]} es del autor {autoraBuscar}')
            libro_de_autor = libro_de_autor + 1
    print (f"El total de los libros de {autoraBuscar} son: {libro_de_autor}")

    

print ("Bienvenido a la biblioteca")
while True:
    menu = 0
    menu_principal()
    try:
        menu = int(input("Ingrese el menu a ingresar:"))
        if menu <= 0 or menu >= 7:
            print("ingrese un valor entre 1-6")
    except ValueError:
        print ("Ingrese un valor entero valido")
    
    if menu == 1:
        agregar(biblioteca_libros)
    if menu == 2:
        listar(biblioteca_libros)
    if menu == 3:
        CambiarEstado(biblioteca_libros)
    if menu == 4:
        eliminar(biblioteca_libros)
    if menu == 5:
        buscarAutor(biblioteca_libros)
    if menu == 6:
        break

