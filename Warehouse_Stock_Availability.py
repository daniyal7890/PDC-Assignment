import logging
import threading
import time

LOG_FORMAT = '%(asctime)s %(threadName)-17s %(levelname)-8s %(message)s'
logging.basicConfig(level=logging.INFO, format=LOG_FORMAT)
items = []
condition = threading.Condition()

class Consumer(threading.Thread):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def consume(self):
        with condition:
            # while handles spurious wakeups and rechecks stock.
            while len(items) == 0:
                logging.info('warehouse empty; customer waiting')
                condition.wait()
            items.pop()
            logging.info('customer purchased 1 item; stock %s', len(items))
            condition.notify()

    def run(self):
        for i in range(20):
            time.sleep(0.02)
            self.consume()

class Producer(threading.Thread):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def produce(self):
        with condition:
            while len(items) == 10:
                logging.info('warehouse full; supplier waiting')
                condition.wait()
            items.append(1)
            logging.info('supplier delivered item; stock %s', len(items))
            condition.notify()

    def run(self):
        for i in range(20):
            time.sleep(0.01)
            self.produce()

def main():
    producer = Producer(name='Supplier')
    consumer = Consumer(name='Customer')
    producer.start(); consumer.start()
    producer.join(); consumer.join()
    print('All warehouse orders completed; stock:', len(items))

if __name__ == '__main__':
    main()
