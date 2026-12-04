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
#print(enumerate())
for i in enumerate():
    print(i)