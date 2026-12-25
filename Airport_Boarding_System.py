from random import randrange
from threading import Barrier, Thread
from time import ctime, sleep

num_runners = 3
finish_line = Barrier(num_runners)
runners = ['Ali', 'Sara', 'Ahmed']

def runner():
    name = runners.pop()
    sleep(randrange(1, 3) / 10)
    print('%s reached airport boarding gate at: %s' % (name, ctime()))
    finish_line.wait()
    print('%s may now proceed with the group' % name)

def main():
    threads = []
    print('GROUP BOARDING STARTED')
    for i in range(num_runners):
        threads.append(Thread(target=runner))
        threads[-1].start()
    for thread in threads:
        thread.join()
    print('All passengers reached the gate. Group boarding complete!')

if __name__ == '__main__':
    main()
