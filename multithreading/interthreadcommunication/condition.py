from threading import  *
import time
#thread communication using condition
c=Condition()
def consumer():
    c.acquire()
    print("consumer waiting")
    time.sleep(5)
    c.wait(5)
    print("consumer go notification and consume items..........")
    c.release()

def producer():
    c.acquire()
    print("producer thread produce the item.........")
    time.sleep(3)
    print("producer thread gives notification by setting condition")
    time.sleep(20)
    c.notify()
    c.release()

th1=Thread(target=consumer)
th2=Thread(target=producer)
th1.start()
th2.start()