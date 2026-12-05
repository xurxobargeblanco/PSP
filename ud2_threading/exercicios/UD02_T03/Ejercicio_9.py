
from threading import Lock, Condition, Event, Thread
from time import sleep
from random import uniform


class Almacen:

    def __init__(self):
        self.__stock = 50

        self.__candado = Lock()
        self.__condicion = Condition(self.__candado)
        self.__peche = Event()

    def vender(self):

        while not self.__peche.is_set():

            with self.__condicion:

                while self.__stock < 15 and not self.__peche.is_set():
                    print("Vendedor esperando stock...")
                    self.__condicion.wait()

                if self.__peche.is_set():
                    break

                self.__stock -= 15

                print(f"Venta realizada. Stock actual: {self.__stock}")

                self.__condicion.notify_all()

            sleep(uniform(1, 2))

        print("Vendedor: sistema cerrado.")

    def reabastecer(self):

        while not self.__peche.is_set():

            with self.__condicion:

                while self.__stock > 10 and not self.__peche.is_set():
                    self.__condicion.wait()

                if self.__peche.is_set():
                    break

                while self.__stock <= 10:
                    self.__stock += 10
                    print(f"Reabastecimiento realizado. Stock: {self.__stock}")

                self.__condicion.notify_all()

        print("Reabastecedor: sistema cerrado.")

    def cerrarSistema(self):

        sleep(15)

        with self.__condicion:

            self.__peche.set()

            self.__condicion.notify_all()

        print("Jefe de turno: cerrando almacen.")


if __name__ == "__main__":

    almacen = Almacen()

    vendedor = Thread(target=almacen.vender)
    reabastecedor = Thread(target=almacen.reabastecer)
    jefe = Thread(target=almacen.cerrarSistema)

    vendedor.start()
    reabastecedor.start()
    jefe.start()

    vendedor.join()
    reabastecedor.join()
    jefe.join()

    print("Todos los trabajadores han terminado.")
