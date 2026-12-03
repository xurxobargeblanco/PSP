from threading import Timer, Barrier
from random import uniform
from time import sleep

barrera = Barrier(3)

def reportarEstado(nombre):
    print(f"{nombre} ha recibido la orde de rastreo")

    timer = Timer(10,iniciarDisparo(nombre=nombre))

    


def iniciarDisparo(nombre):
    print(f"{nombre} ha reportado su estado")

    barrera.wait()

