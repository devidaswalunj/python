from threading import *
import time
def f1():
    time.sleep(5)
    print("child thread name: ", current_thread().name)

th1=Thread(target=f1, name="child1")
th2=Thread(target=f1, name="child2")
th3=Thread(target=f1, name="child3")
th1.start()
th2.start()
th3.start()
print("is child1 thread alive?:", th1.is_alive())
print("is child2 thread alive?:", th2.is_alive())
print("is child3 thread alive?:", th3.is_alive())
time.sleep(12)
print("is child1 thread alive?:", th1.is_alive())
print("is child2 thread alive?:", th2.is_alive())
print("is child3 thread alive?:", th3.is_alive())