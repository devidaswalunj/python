#creating thread without overriding runmethod  // without Thread class inherit
from threading import *
import time

class MyThread():
    def show(self):
        for i in range(5):
            time.sleep(1)
            print("child thread")

t=MyThread()
th1=Thread(target=t.show)
th1.start()

for i in range(5):
    time.sleep(1)
    print("main thread")

print("end of application")
