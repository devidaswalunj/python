#creating thread with overriding run method
from threading import *
import time

class Mythread(Thread):
    def run(self):
        for i in range(5):
            time.sleep(1)
            print("child thread")

th1=Mythread()
th1.start()

for i in range(5):
    time.sleep(1)
    print("main thread")

print("end of application")
