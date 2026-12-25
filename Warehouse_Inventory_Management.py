import threading
import time
import random

class Box:
    def __init__(self):
        self.lock = threading.RLock()
        self.total_items = 10  # Warehouse starts with ten items.

    def execute(self, value):
        with self.lock:
            self.total_items += value

    def add(self):
        with self.lock:
            self.execute(1)

    def remove(self):
        with self.lock:
            if self.total_items > 0:
                self.execute(-1)
            else:
                print('Warehouse out of stock')

def adder(box, items):
    print('{} items to RECEIVE'.format(items))
    while items:
        box.add()
        time.sleep(0.05)
        items -= 1
        print('Received item; remaining to receive:', items)

def remover(box, items):
    print('{} items to DISPATCH'.format(items))
    while items:
        box.remove()
        time.sleep(0.05)
        items -= 1
        print('Dispatched request; remaining:', items)

def main():
    box = Box()
    t1 = threading.Thread(target=adder, args=(box, random.randint(10, 12)))
    t2 = threading.Thread(target=remover, args=(box, random.randint(1, 10)))
    t1.start(); t2.start()
    t1.join(); t2.join()
    print('Final warehouse stock:', box.total_items)

if __name__ == '__main__':
    main()
