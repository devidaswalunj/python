from threading import Thread, current_thread
import time
def f1():
    for i in range(5):
        time.sleep(5)
        print("child1 thread name: ", current_thread().name)

th1=Thread(target=f1, name="child1")
th1.start()
#th1.join()# wait for child thread to complete its execution
th1.join(8)# wait for child thread to complete its execution for 8 seconds
for i in range(5):
    time.sleep(5)
    print("main thread name: ", current_thread().name)