import threading
import time

salida = threading.Event()

def corredor(nombre):

    print(f"{nombre} esperando señal de salida")

    salida.wait()

    print(f"{nombre} arranca la carrera")


if __name__ == "__main__":

    lista_hilos = [threading.Thread(target=corredor, args=(i,)) for i in range(1,6)]

    for h in lista_hilos: h.start()

    time.sleep(5)

    salida.set()

    for h in lista_hilos: h.join()
