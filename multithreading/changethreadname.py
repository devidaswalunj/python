from threading import *
import time

#2 changing the thread name in callling thread
print("Current thread name:", current_thread().name)
current_thread().name="fortune"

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
print("end of application")






#1 in the function name change thread name
# print("Current thread name:", current_thread().name)
# current_thread().name="fortune"

# def f1():
#     current_thread().name="python"
#     time.sleep(1)
#     print("current thread in f1:", current_thread().name)

# def f2():
#     current_thread().name="java"
#     time.sleep(1)
#     print("current thread in f2:", current_thread().name)

# th1=Thread(target=f1)
# th2=Thread(target=f2)
# th1.start()
# th2.start()
# print("end of application")