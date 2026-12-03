# POO
import threading
import queue
import time
import random

class Buscador:

    def __init__(self):
        self.__cola = queue.Queue()

    def crearTareas(self):

        urls = [f"https://web.com/pagina{i}" for i in range(1, 51)]

        for url in urls:
            self.__cola.put(url)

    def worker(self):

       while True:
           
        url = self.__cola.get()

        if url is None: 
            self.__cola.task_done()
            break
           
        time.sleep(random.uniform(0.5,1))

        print(f"Procesando URL: {url}")

        self.__cola.task_done()

    def finalizarWorkers(self):
        for i in range(3):
            self.__cola.put(None)

    def esperarTareas(self):
        self.__cola.join()
        
if __name__ == "__main__":
    buscador = Buscador()

    buscador.crearTareas()

    lista_hilos = [threading.Thread(target=buscador.worker) for i in range(3)]

    for h in lista_hilos: h.start()

    buscador.finalizarWorkers()

    buscador.esperarTareas()

    for h in lista_hilos:
        h.join()

    print("Tareas terminadas")

    