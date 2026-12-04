from threading import *
import time
#check thread which is active
print("Current thread name:", current_thread().name)
current_thread().name="fortune"

def f1():
    time.sleep(1)
    print("current thread in f1:", current_thread().name)

def f2():
    time.sleep(1)
    print("current thread in f2:", current_thread().name)
print("current active thread:", active_count())
th1=Thread(target=f1, name="python")
th2=Thread(target=f2, name="java")
th1.start()
th2.start()
print("current active thread:", active_count())
print("end of application")
time.sleep(6)
print("current active thread:", active_count())