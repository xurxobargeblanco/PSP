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
