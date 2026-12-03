from threading import Timer, Barrier

barrera = Barrier(3)


def reportarEstado(nombre):

    print(f"{nombre} ha recibido la orden de rastreo")

    timer = Timer(10, iniciarDisparo, args=(nombre,))

    timer.start()


def iniciarDisparo(nombre):

    print(f"{nombre} ha reportado su estado")

    barrera.wait()

    print("¡¡¡ INICIANDO FASE DE DISPARO !!!")


if __name__ == "__main__":

    satelites = ["Sat-A", "Sat-B", "Sat-C"]

    
    for satelite in satelites:
        reportarEstado(satelite)



