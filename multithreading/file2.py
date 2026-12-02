from threading import *
import time

def f1():
    for i in range(5):
        time.sleep(1)
        print("child thread")

th1=Thread(target=f1())
th1.start()

for i in range(5):
    time.sleep(1)
    print("main thread")

print("end of application")