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
        # As in the original _2 example, only logging is locked.
        threadLock.acquire()
        try:
            print('---> ' + self.name + ' transaction started in process ' + str(os.getpid()))
        finally:
            threadLock.release()
        time.sleep(self.duration)
        print('---> ' + self.name + ' transaction processing finished')

def main():
    start_time = time.time()
    threads = [MyThreadClass('Bank request #{} '.format(i), randint(1, 3) / 10)
               for i in range(1, 10)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print('All requests finished')
    print('--- %s seconds ---' % (time.time() - start_time))

if __name__ == '__main__':
    main()
