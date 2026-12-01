
from threading import Semaphore, Thread
import time
import random

semaforo = Semaphore(3)


class Cliente:

    def __init__(self, cliente_id, semaforo):
        self.__cliente_id = cliente_id
        self.__semaforo = semaforo

    def usarCabina(self):

        print(f"El cliente {self.__cliente_id} está esperando para entrar al probador")

        with self.__semaforo:

            print(f"El cliente {self.__cliente_id} está en el probador")

            time.sleep(random.uniform(2, 5))

            print(f"El cliente {self.__cliente_id} ha salido del probador")


if __name__ == "__main__":

    lista_hilos = []

    for i in range(1, 9):

        cliente = Cliente(i, semaforo)

        hilo = Thread(target=cliente.usarCabina)

        lista_hilos.append(hilo)

    for h in lista_hilos:
        h.start()

    for h in lista_hilos:
        h.join()

    print("Todos los clientes han acabado")
