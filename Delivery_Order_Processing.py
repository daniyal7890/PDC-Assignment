import time
import os
from random import randint
from threading import Thread

class MyThreadClass(Thread):
    def __init__(self, name, duration):
        Thread.__init__(self)
        self.name = name
        self.duration = duration

    def run(self):
        print('---> ' + self.name + ' delivery started, process ID ' + str(os.getpid()))
        time.sleep(self.duration)
        print('---> ' + self.name + ' delivered')

def main():
    start_time = time.time()
    # Same original nine-thread structure, with shorter simulated durations.
    threads = [MyThreadClass('Delivery #{} '.format(i), randint(1, 3) / 10)
               for i in range(1, 10)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print('All deliveries completed')
    print('--- %s seconds ---' % (time.time() - start_time))

if __name__ == '__main__':
    main()
