from  threading import *
import time 
#print currentthread
#print(current_thread().name)

def f1():
    for i in range(5):
        time.sleep(1)
        print("child thread")

f1()
for i in range(5):
    print("main thread")

print("end of appplication")