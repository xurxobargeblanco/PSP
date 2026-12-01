
import threading
import time

salida = threading.Event()


class Corredor:

    def __init__(self, nombre, salida):
        self.__nombre = nombre
        self.__salida = salida

    def carrera(self):

        print(f"{self.__nombre} esperando señal de salida")

        self.__salida.wait()

        print(f"{self.__nombre} arranca la carrera")


if __name__ == "__main__":

    lista_hilos = []

    for i in range(1, 6):

        corredor = Corredor(f"Corredor {i}", salida)

        hilo = threading.Thread(target=corredor.carrera)

        lista_hilos.append(hilo)

    for h in lista_hilos:
        h.start()

    time.sleep(5)

    print("¡ SALIDA !")

    salida.set()

    for h in lista_hilos:
        h.join()

    print("Todos los corredores han acabado")
