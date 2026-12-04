from threading import Thread, current_thread
import time
def f1():
    for i in range(1,12):
        time.sleep(2)
        print(f"class{i} ")

th1=Thread(target=f1)
th1.daemon=True
th1.start()

time.sleep(8)
print("exam ended")




#1
# print("is current thread a daemon?:", current_thread().daemon)
# def f1():
#     for i in range(5):
#         time.sleep(5)
#         print("child1 thread name: ")

# th1=Thread(target=f1)
# print("is child1 thread a daemon?:", th1.daemon)
# th1.daemon=True
# print("is child1 thread a daemon?:", th1.daemon)
# th1.start()