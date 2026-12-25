import threading
import time

# Original function-based thread creation: each thread handles an order.
def my_func(thread_number):
    print('Chef {} started preparing order {}'.format(thread_number, thread_number))
    time.sleep(0.2)
    print('Chef {} completed order {}'.format(thread_number, thread_number))

def main():
    threads = []
    for i in range(10):
        t = threading.Thread(target=my_func, args=(i,))
        threads.append(t)
        t.start()
    # Join outside the loop so orders can overlap.
    for t in threads:
        t.join()
    print('All restaurant orders completed')

if __name__ == '__main__':
    main()
