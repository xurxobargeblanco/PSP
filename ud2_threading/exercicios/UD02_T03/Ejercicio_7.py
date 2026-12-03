from threading import Barrier, Thread
from random import uniform
from time import sleep

barrera = Barrier(5)

def desarrollar(nombre):
    
    print(f"{nombre} comienza la fase de codificación")

    sleep(uniform(3,8))

    print(f"{nombre} ha terminado de codificar")

    barrera.wait()

    print(f"{nombre} comienza la reunion de integración")

    sleep(3)

    print(f"{nombre} ha terminado la reunion")


if __name__ == "__main__":

    lista_hilos = [Thread(target=desarrollar, args=(f"programador {i}",)) for i in range(1,6)]

    for h in lista_hilos: h.start()

    for h in lista_hilos: h.join()

    print(f"Todos los desarrolladores han terminado")


