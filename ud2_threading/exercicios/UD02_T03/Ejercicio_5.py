import threading

buffer = []

condition = threading.Condition()

def ensamblador():

    for i in range(1, 11):

        with condition:

            while len(buffer) >= 5:
                condition.wait()

            buffer.append(f"Pieza {i}")

            print(f"Ensamblador produce: Pieza {i}")
            print(f"Buffer: {buffer}")

            condition.notify_all()

def empaquetador():

    for i in range(5):

        with condition:

            while len(buffer) < 2:
                condition.wait()

            pieza1 = buffer.pop(0)
            pieza2 = buffer.pop(0)

            print(f"Empaquetador recoge: {pieza1} y {pieza2}")
            print(f"Buffer: {buffer}")

            condition.notify_all()


if __name__ == "__main__":

    hilo_productor = threading.Thread(target=ensamblador)
    hilo_consumidor = threading.Thread(target=empaquetador)

    hilo_productor.start()
    hilo_consumidor.start()

    hilo_productor.join()
    hilo_consumidor.join()

    print("Fabricación y empaquetado finalizados")


