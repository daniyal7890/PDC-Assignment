import threading
import time
from queue import Queue

orders = Queue()
drivers = threading.Semaphore(2)

def restaurant():
    for order_id in range(1, 7):
        time.sleep(0.2)
        print(f'Restaurant prepared order #{order_id}')
        orders.put(order_id)
    for _ in range(3):
        orders.put(None)

def delivery_worker(worker_id):
    while True:
        order_id = orders.get()
        try:
            if order_id is None:
                return
            with drivers:
                print(f'Driver {worker_id} delivering order #{order_id}')
                time.sleep(1)
                print(f'Driver {worker_id} delivered order #{order_id}')
        finally:
            orders.task_done()

if __name__ == '__main__':
    workers = [threading.Thread(target=delivery_worker, args=(i,)) for i in range(1, 4)]
    for worker in workers:
        worker.start()
    producer = threading.Thread(target=restaurant)
    producer.start()
    producer.join()
    orders.join()
    for worker in workers:
        worker.join()
    print('All orders delivered!')
