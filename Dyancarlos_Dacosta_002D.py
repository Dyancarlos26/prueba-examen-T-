# def diccionario_peliculas(tituloPelicula:str, generoPelicula: str, duracionMinutos:int, clasificacionPeliculas:str,  idiomaPelicula:str, tresdePelicula:str):
peliculas = {
    'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
    'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
    'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español',False],
    'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
    'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
    'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles',False],
}

cartelera = {
    'P101': [5990, 40],
    'P102': [7990, 0],
    'P103': [4990, 25],
    'P104': [6990, 12],
    'P105': [8990, 8],
    'P106': [7490, 3],

}


def agregar_pelicula (tituloPelicula:str, generoPelicula: str, duracionMinutos:int, clasificacionPeliculas:str,  idiomaPelicula:str, tresdePelicula:str,):
    peliculas = {
        "titulo_pelicula": tituloPelicula, 
        "genero_pelicula": generoPelicula,
        "duracion_minutos": duracionMinutos,
        "clasificacion_peliculas": idiomaPelicula,
        "3D_pelicula": tresdePelicula
    }

def validar_clasificacion(mensaje:str)-> str:
    while True:
        clasificacion = input(mensaje)
        if clasificacion != "A" or (clasificacion != "B") or (clasificacion != "C"):
            print("opcion no valida, escriba una de las siguientes opciones (A - B - C)")
        else:
            return clasificacion 

def validar_texto(mensaje: str) -> str:
    while True:
        valor = input(mensaje)
        if valor == 0:
            print("no puede estar vacio")
        elif len(valor) == " ":
            print("no puede contener espacios ")
        else:
            return valor
        




def validar_entero_possitivo(mensaje:str) -> int:
    while True:
        try:
            valor = int(input(mensaje))
            if valor == 0:
                print("el valor no puede ser igual a 0")
            elif valor < 0:
                print("el valor debe contener un entero positivo")
            else:
                return valor
        except Exception:
            print("no se puede ingresar texto solo un valor enetero positivo")

def cupos_genero(genero:str):
    nombre_genero = input(genero) 
    for i in peliculas:
        if peliculas == nombre_genero:
            print(peliculas)

            



def menu():
    while True:
        print("======= MENU =======") 
        print("[1] - cupos por genero ")
        print("[2] - busqueda de peeliculas por rango de genero")
        print("[3] - actualizar precio de la pelicula ")
        print("[4] - agregar pelicula ")
        print("[5] - eliminar pelicula ")
        print("[6] - salir")

        opc = validar_entero_possitivo("ingrese una opcion: ")

        if opc == 1:
            genero_cupos = cupos_genero("ingrese el genero que desea buscar: ")



            



        if opc == 2:
            print("opc2")
        if opc == 3:
            print("opc3")
        if opc == 4:
            print("opc4")
        if opc == 5:
            print("opc5")
        if opc == 6:
            print("El programa fue finalizado...")
            break


            







menu()


