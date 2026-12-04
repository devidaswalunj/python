from threading import  *
import time
#thread communication using event
e=Event()

def consumer():
    print("consumer waiting for updation")
    e.wait()
    time.sleep(5)
    print("consumer go notification and consume items..........")

def producer():
    time.sleep(2)
    print("producer thread produce the item.........")
    time.sleep(5)
    print("producer thread gives notification by setting event")
    e.set()

th1=Thread(target=producer)
th2=Thread(target=consumer)
th1.start()
th2.start()