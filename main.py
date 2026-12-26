import time
import pandas as pd


df = pd.read_csv("pelis.csv")
df1 = pd.read_csv("falta.csv")

def main():
    print("="*30)
    print("YOUR FAVORITE MOVIE IS HERE!!!")
    print("1. Agregar nueva pelicula")
    print("2. Ver mi tabla de pelis")
    print("3. Salir")
    print("="*30)
    n = input("Elige una opcion: ")

    while n not in ["1", "2", "3"]:
        print("Opcion invalida")
        n = input("Elige una opcion: ")
    if int(n) == 1:
        opcion1()
        ordenar_mayorAmenor()
    elif int(n) == 2:
        opcion2()
    elif int(n) == 3:
        print("Hasta pronto!!")
        ...


def opcion1():
    pelicula = input("Nombre de la pelicula: ").strip().title()
    peli = almacenamiento(pelicula)
    if peli == "pelicula en pelis":
        calificacion = df.loc[df["Nombre"] == pelicula, "Calificacion"].values[0]
        print(f"La pelicula ya se encuentra en pelis: {pelicula} | {calificacion} ")
        rpta = input("Quieres modificar la calificacion? (si/no): ")
        while rpta not in ["si", "no"]:
            rpta = input("solo puede responder con si o no: ")
        if rpta == "si":
            calificacion = input("Que te parecio la pelicula del 1 al 10: ")
            modificar_pelis(pelicula)
            agregar_pelicula(pelicula, calificacion)
        else:
            ...

    elif peli == "pelicula en falta":
        print("La pelicula se encuentra en pendientes")
        rpta = input("¿Quieres calificar la pelicula? (si/no): ")
        while rpta not in ["si", "no"]:
            rpta = input("solo puede responder con si o no: ")
        if rpta == "si":
            calificacion = input("Que te parecio la pelicula del 1 al 10: ")
            modificar_falta(pelicula)
            agregar_pelicula(pelicula, calificacion)
        else:
            ...
    else:
        calificacion = input("Que te parecio la pelicula del 1 al 10 (todavia no lo has visto (t)): ")
        agregar_pelicula(pelicula, calificacion)



def opcion2():
    ab = input("cual tabla deseas ver (pelis/falta): ")
    while not ab in ["falta", "pelis"]:
        ab = input("solo puede responder con pelis o falta: ")
    if ab == "pelis":
        print(df)
        rpta1 = input("Prefieres modificar la calificacion de alguna de estas peliculas?(si/no/salir): ")
        if rpta1 == "si":
            wichmovie = input("Nombre de la pelicula que prefieres modificar: ").strip().title()
            peli = almacenamiento(wichmovie)
            while peli != "pelicula en pelis":
                wichmovie = input("Ingrese el nombre que aparece en la tabla: ").strip().title()
                peli = almacenamiento(wichmovie)
            calificacion = input("Que te parecio la pelicula del 1 al 10: ")
            modificar_pelis(wichmovie)
            agregar_pelicula(wichmovie, calificacion)
            ordenar_mayorAmenor()

        elif rpta1 == "no":
            main()
        else:
            print("Hasta pronto!!")

    else:
        print(df1)
        rpta1 = input("Enter para ir al menu y s para salir")
        if rpta1 == "":
            main()
        else:
            ...

def modificar_pelis(pelicula):
    global df
    df = df[df["Nombre"] != pelicula]
    df.to_csv("pelis.csv", index=False)

def modificar_falta(pelicula):
    global df1
    df1 = df1[df1["Nombre"] != pelicula]
    df1.to_csv("falta.csv", index=False)

def almacenamiento(pelicula):
    global df, df1

    if pelicula in df["Nombre"].values:
        return "pelicula en pelis"
    elif pelicula in df1["Nombre"].values:
        return "pelicula en falta"


def agregar_pelicula(pelicula, calificacion):
    global df, df1
    if calificacion != "t":
        nueva_peli = pd.DataFrame({"Nombre": [pelicula],
                                   "Calificacion": [calificacion]
                                   })
        df = pd.concat([df, nueva_peli], ignore_index=True)
        df.to_csv("pelis.csv", index=False)
        ordenar_mayorAmenor()
        df = pd.read_csv("pelis.csv")
        print("Identificando.")
        time.sleep(0.3)
        print("Ejecutando..")
        time.sleep(0.3)
        print("Agregando...")
        time.sleep(0.6)
        print("Genial!! tu pelicula fue agregada a pelis")
        print(f"Nombre: {pelicula} | Calificacion: {calificacion}")
        print()
        respuesta = input("Presiona enter para salir(r->recalificar/m->menu/a->añadir otro)...")
        if respuesta == "r":
            calificacion = input("Que te parecio la pelicula del 1 al 10: ")
            modificar_pelis(pelicula)
            agregar_pelicula(pelicula, calificacion)
        elif respuesta == "m":
            main()
        elif respuesta == "a":
            opcion1()
        else:
            print("Hasta pronto!!")

    else:
        falta_ver = pd.DataFrame({"Nombre": [pelicula]})
        df1 = pd.concat([df1, falta_ver], ignore_index=True)
        df1.to_csv("falta.csv", index=False)
        respuesta = input("Presiona enter para salir(m->menu/a->añadir otro)...)")

        if respuesta == "m":
            main()
        elif respuesta == "a":
            opcion1()
        else:
            print("Hasta pronto!!")


def ordenar_mayorAmenor():

    pel = open("pelis.csv", "r")
    lista_prepelis = [i for i in pel][1:]
    pel.close()
    lista_pelis = [i.strip().split(",") for i in lista_prepelis]
    lista_pelis_limpia = [[l[0], float(l[1])] for l in lista_pelis]
    lista_pelis_limpia = bubble_sort(lista_pelis_limpia)
    rwrite = open("pelis.csv", "w")
    rwrite.write("Nombre,Calificacion\n")
    for i in lista_pelis_limpia:
        rwrite.write(str(i[0]) + "," + str(i[1]) + "\n")
    rwrite.close()


def bubble_sort(lista_pelis_limpia):
    for tope in range(len(lista_pelis_limpia)-1, 0, -1):
        for i in range(tope):
            if lista_pelis_limpia[i][1] < lista_pelis_limpia[i+1][1] :
                temp = lista_pelis_limpia[i]
                lista_pelis_limpia[i] = lista_pelis_limpia[i+1]
                lista_pelis_limpia[i+1] = temp
    return lista_pelis_limpia




def pendientes_pelis(pelicula):
    calificacion = input("Que te parecio la pelicula del 1 al 10 (todavia no lo has visto (t)): ")
    almacenamiento(pelicula, calificacion)




if __name__ == "__main__":
    main()