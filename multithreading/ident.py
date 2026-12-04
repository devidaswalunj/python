from threading import *
import time

#2 changing  thread id
print("Current thread name:", current_thread().name)
current_thread().name="fortune"
print("main thread ident: ",current_thread().ident)
def f1():
    time.sleep(1)
    print("current thread in f1:", current_thread().name)

def f2():
    time.sleep(1)
    print("current thread in f2:", current_thread().name)

th1=Thread(target=f1, name="python")
th2=Thread(target=f2, name="java")
th1.start()
th2.start()
print("f1 thread ident: ",th1.ident)
print("f2 thread ident: ",th2.ident)
print("end of application")