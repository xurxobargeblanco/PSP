
import threading
import time
import random

meses = ('enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio',
         'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre')


class Cuenta:

    def __init__(self, saldo=0):
        self.__saldo = saldo
        self.__candado = threading.Lock()

    def retirar(self, cantidad):
        with self.__candado:
            if cantidad <= self.__saldo:
                self.__saldo -= cantidad
                return self.__saldo
            return None

    def ingresar(self, cantidad):
        with self.__candado:
            self.__saldo += cantidad

    @property
    def saldo(self):
        with self.__candado:
            return self.__saldo


class Persona(threading.Thread):

    def __init__(self, cuenta, gasto_fijo, nombre):
        super().__init__()
        self.nombre = nombre
        self.__cuenta = cuenta
        self.__gasto_fijo = gasto_fijo

    def run(self):
        for m in meses:
            print(f"Mes: {m}, Saldo actual: {self.__cuenta.saldo}")

            time.sleep(random.uniform(0.2, 0.8))

            saldo_actualizado = self.__cuenta.retirar(self.__gasto_fijo)

            if saldo_actualizado is not None:
                print(f"{self.nombre} retiró {self.__gasto_fijo}, saldo actual: {saldo_actualizado}")
            else:
                print(f"{self.nombre} no puede retirar dinero. Saldo insuficiente.")


if __name__ == "__main__":

    cuenta_corriente = Cuenta(10000)

    p1 = Persona(cuenta_corriente, 100, "P1")
    p2 = Persona(cuenta_corriente, 500, "P2")

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    print(f"Estado de la cuenta: {cuenta_corriente.saldo}")
