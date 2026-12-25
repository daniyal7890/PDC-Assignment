import logging
import threading
import time
import random

LOG_FORMAT = '%(asctime)s %(threadName)-17s %(levelname)-8s %(message)s'
logging.basicConfig(level=logging.INFO, format=LOG_FORMAT)
semaphore = threading.Semaphore(0)
item = 0

def consumer():
    logging.info('Packaging worker waiting for product')
    semaphore.acquire()
    logging.info('Packaging worker received product number {}'.format(item))

def producer():
    global item
    time.sleep(0.1)
    item = random.randint(100, 999)
    logging.info('Factory produced product number {}'.format(item))
    semaphore.release()

def main():
    # Preserve original paired producer/consumer threads and semaphore handshake.
    for i in range(10):
        t1 = threading.Thread(target=consumer)
        t2 = threading.Thread(target=producer)
        t1.start(); t2.start()
        t1.join(); t2.join()
    print('Factory shift completed')

if __name__ == '__main__':
    main()
