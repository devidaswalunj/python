from threading import *
import time
#semaphore
l= Semaphore(1)
def display(name): 
    l.acquire()
    for i in range(3):
        print("good morning",end=" ")
        time.sleep(1)
        print(name)
    l.release()

th1=Thread(target=display, args=("DEV",))
th2=Thread(target=display, args=("RAJ",))
th3=Thread(target=display, args=("ashish",))
th4=Thread(target=display, args=("rohit",))
th5=Thread(target=display, args=("swapnil",))
th6=Thread(target=display, args=("kiran",))
th7=Thread(target=display, args=("sai",))
th8=Thread(target=display, args=("om",))
th1.start()
th2.start()
th3.start()
th4.start()
th5.start()
th6.start()
th7.start()
th8.start()



#2 synchronization using rlock()
# r=RLock()
# def factorial(x):
#     r.acquire(),
#     if x == 1 or x == 0:
#         f = 1
#     else:
#         f = x * factorial(x-1)
#     r.release()
#     return f
    
# def result(n):
#     print(f"Factorial of {n} is {factorial(n)}")
# th1=Thread(target=result, args=(4,))
# th2=Thread(target=result, args=(6,))
# th1.start()
# th2.start()  




#1 synchronization using lock
# l=Lock()
# def display(name):
#     l.acquire()
#     for i in range(3):
#         print("good morning")
#         time.sleep(3)
#         print(name)
#     l.release()

# th1=Thread(target=display, args=("DEV",))
# th2=Thread(target=display, args=("RAJ",))
# th1.start()
# th2.start()