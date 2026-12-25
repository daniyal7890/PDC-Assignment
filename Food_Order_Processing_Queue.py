"""Thread synchronisation with queue: restaurant order dispatch."""
from threading import Thread
from queue import Queue
import time
import random

class Producer(Thread):
    def __init__(self, queue):
        Thread.__init__(self)
        self.queue = queue

    def run(self):
        for i in range(5):
            item = random.randint(100, 256)
            self.queue.put(item)
            print('Kitchen added order #{} to queue by {}'.format(item, self.name))
            time.sleep(0.05)
        # Stop one consumer per sentinel, preventing the original infinite wait.
        for _ in range(3):
            self.queue.put(None)

class Consumer(Thread):
    def __init__(self, queue):
        Thread.__init__(self)
        self.queue = queue

    def run(self):
        while True:
            item = self.queue.get()
            try:
                if item is None:
                    return
                print('Delivery worker {} picked up order #{}'.format(self.name, item))
                time.sleep(0.05)
            finally:
                self.queue.task_done()

if __name__ == '__main__':
    queue = Queue()
    t1 = Producer(queue)
    t2 = Consumer(queue)
    t3 = Consumer(queue)
    t4 = Consumer(queue)
    t1.start(); t2.start(); t3.start(); t4.start()
    t1.join()
    queue.join()
    t2.join(); t3.join(); t4.join()
    print('All restaurant deliveries dispatched')
