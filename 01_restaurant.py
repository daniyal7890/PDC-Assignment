import threading
import time

def prepare_order(customer, food, duration):
    chef = threading.current_thread().name
    print(f'{chef} preparing {food} for {customer}')
    time.sleep(duration)
    print(f'{chef} completed {customer}\'s {food}')

def main():
    orders = [('Ali','Burger',3),('Ahmed','Pizza',5),('Sara','Pasta',2),('Ayesha','Sandwich',4)]
    threads = []
    start = time.time()
    for i, order in enumerate(orders):
        t = threading.Thread(target=prepare_order, args=order, name=f'Chef-{i+1}')
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    print('All orders completed!')
    print(f'Total time: {time.time()-start:.2f}s')

if __name__ == '__main__':
    main()
