import threading
import time

class Warehouse:
    def __init__(self, capacity=5):
        self.capacity = capacity
        self.stock = 0
        self.lock = threading.RLock()
        self.condition = threading.Condition(self.lock)

    def change_stock(self, amount):
        with self.lock:
            self.stock += amount
            print(f'Stock updated: {self.stock}/{self.capacity}')

    def produce(self, count):
        for _ in range(count):
            with self.condition:
                while self.stock == self.capacity:
                    print('Warehouse full. Supplier waiting...')
                    self.condition.wait()
                self.change_stock(1)
                self.condition.notify_all()
            time.sleep(0.2)

    def consume(self, count):
        for _ in range(count):
            with self.condition:
                while self.stock == 0:
                    print('Out of stock. Customer waiting...')
                    self.condition.wait()
                self.change_stock(-1)
                self.condition.notify_all()
            time.sleep(0.5)

if __name__ == '__main__':
    warehouse = Warehouse(capacity=5)
    supplier = threading.Thread(target=warehouse.produce, args=(10,))
    customer = threading.Thread(target=warehouse.consume, args=(10,))
    supplier.start()
    customer.start()
    supplier.join()
    customer.join()
    print('All deliveries and purchases completed.')
