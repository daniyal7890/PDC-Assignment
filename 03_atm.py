import threading
import time

balance = 5000
lock = threading.Lock()

def withdraw(customer, amount, use_lock):
    global balance
    if use_lock:
        lock.acquire()
    try:
        print(f'{customer} checking balance...')
        if balance >= amount:
            old_balance = balance
            time.sleep(1)
            balance = old_balance - amount
            print(f'{customer} withdrew Rs.{amount}')
        else:
            print(f'{customer}: Insufficient balance')
    finally:
        if use_lock:
            lock.release()

def run_atm(use_lock):
    global balance
    balance = 5000
    print('\nLock enabled:', use_lock)
    t1 = threading.Thread(target=withdraw, args=('Ali',3000,use_lock))
    t2 = threading.Thread(target=withdraw, args=('Ahmed',3000,use_lock))
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    print('Final balance:', balance)

if __name__ == '__main__':
    run_atm(False)
    run_atm(True)
