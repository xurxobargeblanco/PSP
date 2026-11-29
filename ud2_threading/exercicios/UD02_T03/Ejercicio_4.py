import threading
import time

def ejecutar_backup():
    print("¡Backup realizado!")

def trabajo_en_curso():
    print("Comienza el trabajo")
    time.sleep(15)
    print("Trabajo acabado")

if __name__ == "__main__":

    temporizador = threading.Timer(10, ejecutar_backup)

    temporizador.start()

    trabajo_en_curso()

    print("Programa finalizado")
  