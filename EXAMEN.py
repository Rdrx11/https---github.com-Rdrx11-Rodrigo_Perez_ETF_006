peliculas = {
    'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
    'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
    'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False],
    'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
    'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
    'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles', False],
}

cartelera = {
    'P101': [5990, 40],
    'P102': [7990, 0],
    'P103': [4990, 25],
    'P104': [6990, 12],
    'P105': [8990, 8],
    'P106': [7490, 3],
}

def Menu():
    print ("========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por género")
    print("2. Búsqueda de películas por rango de precio")
    print("3. Actualizar precio de película")
    print("4. Agregar película")
    print("5. Eliminar película")
    print("6. Salir")
    print("=====================================")

def mostrarPelis(Peli):
    for codigo, pelicula in Peli.items():
        print(f"{codigo}: {pelicula}")
mostrarPelis(peliculas)


def cupos_genero(genero):
    TipGen= 0
    for codigo, pelicula in peliculas.items():
        if genero[codigo][0].lower()==genero.lower():
            TipGen+=pelicula
    print(f"las peliculas de ese genero son: {pelicula}")


def busqueda_precio(p_min, p_max):
    ListaPrecio=[]
    
    ListaPrecio()

    for id, pelicula in peliculas.items:
        if p_min>=pelicula>=p_max:
            print(f"{id}: {pelicula}")

def actualizar_precio(codigo, nuevo_precio):
    for id, precio in cartelera.items():
        if codigo==INGcodigo:
            if NuePrecio==nuevo_precio:
                nuevo_precio[id][1].append==precio
    INGcodigo=input("ingrese el codigo de la pelicula: ")
    NuePrecio=int(input)

def agregar_pelicula(codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos):
    NewCodigo=input("ingrese el codigo de la nueva pelicula Ej P108: ")
    for id , codigo in peliculas.items():
        if codigo==NewCodigo:
            if NewCodigo==codigo:
                NewCodigo[id][1].append==codigo
    INGcodigo=input("ingrese el codigo de la pelicula: ")
    if NewCodigo==codigo:
        NewCodigo.strip("")
    NewTitulo=input("ingrese el titulo de la nueva pelicula: ")
    if NewTitulo==titulo:
        NewTitulo.strip("")
    NewGenero=input("ingrese el genero de la nueva pelicula: ")
    if NewGenero==genero:
        NewGenero.strip("")
    NewDuracion=int(input("ingrese la duacion de la nueva pelicula: "))
    if NewDuracion==duracion:
        NewDuracion
    NewClasif=input("ingrese la clasificacion de la nueva pelicula: ")
    if NewClasif != "A":
        print("Solo puede usar las clasificaciones correspondientes")
    if NewClasif != "B":
        print("Solo puede usar las clasificaciones correspondientes")
    if NewClasif!= "C":
        print("Solo puede usar las clasificaciones correspondientes")
    else:
        print("Se ha agragado la nueva pelicula")
    


def eliminar_pelicula(codigo):
        ELEcodigo=("ingrese el codigo de la peli a eliminar: ")
        if ELEcodigo==codigo:
            del codigo(peliculas)
            del codigo(cartelera)
        if ELEcodigo!=codigo:
            print("debe ser ingesar el mismo codigo")
while True:
    Menu()
    op=int(input("ingrese un opcion: "))
    match op:
        case 1:
            busqueda=input("Ingrese el genero que busca: ")
            cupos_genero(peliculas, busqueda)
        case 2:
            p_min=int(input("ingrese el precio minimo: "))
            p_max=int(input("ingrese el precio maximo: "))
            busqueda_precio(p_min, p_max)
        case 3:
            agregar_pelicula()
        case 4:
            eliminar_pelicula()
        case 5:
        case 6:
        case _: