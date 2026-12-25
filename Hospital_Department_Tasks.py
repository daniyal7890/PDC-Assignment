from threading import Thread
import os
import time

class MyThreadClass(Thread):
    def __init__(self, name):
        Thread.__init__(self)
        self.name = name

    def run(self):
        print('Hospital department {} working in process {}'.format(self.name, os.getpid()))
        time.sleep(0.2)
        print('{} completed its task'.format(self.name))

def main():
    thread1 = MyThreadClass('Laboratory')
    thread2 = MyThreadClass('Radiology')
    thread1.start(); thread2.start()
    thread1.join(); thread2.join()
    print('End of hospital tasks')

if __name__ == '__main__':
    main()
