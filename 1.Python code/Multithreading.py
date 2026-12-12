import threading
import time

from Python_Operators import balance

print("current thread:", threading.current_thread())
print("thread name:",threading.current_thread().name)
print("Active Thread Count:",threading.active_count())


def t1():
    print("task-1 started")
    time.sleep(3)
    print("task-1 finished")

def t2():
    print("task-2 started")
    time.sleep(3)
    print("task-2 finished")

thread1 = threading.Thread(target=t1)
thread2 = threading.Thread(target=t2)
thread1.start()
thread2.start()
print("Active Thread Count:",threading.active_count())

#@nd appoach to create thread
#how inheritance used here
class MyThread(threading.Thread):
    def run(self):
        print("run() started")
        time.sleep(3)
        print("run() finished")
thread1 = MyThread()
thread1.start()
thread2 = MyThread()
thread2.start()

def download_file():
    print("download_file started")
    time.sleep(3)
    print("download_file finished")

t1 = threading.Thread(target=download_file)
t1.start()


t1.join()
print("Reading File Data")

def process_data():
    time.sleep(3)

thread = threading.Thread(target=process_data)
thread.start()
print(thread.is_alive())
thread.join()

print(thread.is_alive())

#Thread scheduling :
#Race condition

balance = 1000

def withdraw(amount):
    global balance
    if balance >= amount:
        current_balance = balance
        time.sleep(1)
        balance = current_balance - amount
        print("Withdraw success....")
        print("Remaining Balance : ", balance)
    else:
        print("Insufficient funds")

t1 = threading.Thread(target=withdraw, args=(700,))
t2 = threading.Thread(target=withdraw, args=(700,))

t1.start()
t2.start()

t1.join()
t2.join()

print("Final balance :", balance)