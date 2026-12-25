import logging
import threading
import time
import random

LOG_FORMAT = '%(asctime)s %(threadName)-17s %(levelname)-8s %(message)s'
logging.basicConfig(level=logging.INFO, format=LOG_FORMAT)
items = []
event = threading.Event()
lock = threading.Lock()

class Consumer(threading.Thread):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def run(self):
        # Five orders, rather than the original infinite consumer loop.
        for i in range(5):
            event.wait()
            with lock:
                item = items.pop(0)
                event.clear()  # Acknowledge before producer prepares next order.
            logging.info('Waiter collected ready order %s', item)

class Producer(threading.Thread):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def run(self):
        for i in range(5):
            # Wait until previous order has been collected.
            while event.is_set():
                time.sleep(0.01)
            time.sleep(0.05)
            item = random.randint(100, 999)
            with lock:
                items.append(item)
                logging.info('Chef prepared order %s', item)
                event.set()

if __name__ == '__main__':
    t1 = Producer()
    t2 = Consumer()
    t1.start(); t2.start()
    t1.join(); t2.join()
    print('All five orders served')
