import threading
import time
import os
from threading import Thread
from random import randint

threadLock = threading.Lock()

class MyThreadClass(Thread):
    def __init__(self, name, duration):
        Thread.__init__(self)
        self.name = name
        self.duration = duration

    def run(self):
        # Original lock surrounds the whole simulated service.
        threadLock.acquire()
        try:
            print('---> ATM serving ' + self.name + ', process ID ' + str(os.getpid()))
            time.sleep(self.duration)
            print('---> ATM finished serving ' + self.name)
        finally:
            threadLock.release()

def main():
    start_time = time.time()
    threads = [MyThreadClass('Customer #{} '.format(i), randint(1, 3) / 10)
               for i in range(1, 10)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print('ATM queue finished')
    print('--- %s seconds ---' % (time.time() - start_time))

if __name__ == '__main__':
    main()
