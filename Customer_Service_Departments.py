import threading
import time

# Original three named worker functions represent service departments.
def function_A():
    print(threading.current_thread().name + ' --> starting')
    time.sleep(0.2)
    print(threading.current_thread().name + ' --> finished customer requests')

def function_B():
    print(threading.current_thread().name + ' --> starting')
    time.sleep(0.2)
    print(threading.current_thread().name + ' --> finished customer requests')

def function_C():
    print(threading.current_thread().name + ' --> starting')
    time.sleep(0.2)
    print(threading.current_thread().name + ' --> finished customer requests')

if __name__ == '__main__':
    t1 = threading.Thread(name='Billing Department', target=function_A)
    t2 = threading.Thread(name='Support Department', target=function_B)
    t3 = threading.Thread(name='Returns Department', target=function_C)
    t1.start(); t2.start(); t3.start()
    t1.join(); t2.join(); t3.join()
    print('Customer service shift completed')
