import threading
import time
import random

semaphore = threading.Semaphore(0)

def produtor():
    global item
    time.sleep(10)
    item = random.randint(0,1000)
    print("Item produzido: %s " % item)
    print("Produtor notificando: produzido item numero %s " % item)
    print("Chamando release() para avisar que o item está disponível")
    semaphore.release()

def consumidor():
    print("Tentando consumir item...")
    print("Chamando acquire() e aguardando liberação do produtor")
    semaphore.acquire()
    print("Consumidor notificando: consumido item %s " % item)
    semaphore.release()
    print("\n")

if __name__ == "__main__":
    for i in range(0, 5):
        t1 = threading.Thread(target=produtor)
        t2= threading.Thread(target=consumidor)

        t1.start()
        t2.start()

        t1.join()
        t2.join()
        
    print("Programa encerrado!!!")