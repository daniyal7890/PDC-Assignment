import threading
import time

boarding_open = threading.Event()
all_boarded = threading.Barrier(3)

def passenger(name, delay):
    print(f'{name} waiting for boarding announcement')
    boarding_open.wait()
    time.sleep(delay)
    print(f'{name} boarded the airplane')
    all_boarded.wait()
    print(f'{name} is ready for departure')

def airport_staff():
    print('Staff checking the gate...')
    time.sleep(1)
    print('Boarding is now OPEN!')
    boarding_open.set()

if __name__ == '__main__':
    people = [('Ali',1),('Sara',2),('Ahmed',3)]
    threads = [threading.Thread(target=passenger, args=person) for person in people]
    for t in threads:
        t.start()
    staff = threading.Thread(target=airport_staff)
    staff.start()
    for t in threads:
        t.join()
    staff.join()
    print('All passengers boarded. Flight ready to depart!')
