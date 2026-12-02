from threading import Thread
import time

#creating thread with overriding run method  / with extending class
class MyThread(Thread):
    def  run(self):
        for i in range(5):
            time.sleep(1)
            print("child thread")
            print()
t1=MyThread()
t2=MyThread()
t3=MyThread()
t1.start()
t2.start()
t3.start()






#thread with different functions excuting simultaneously
# def show():
#     for i in range(5):
#         time.sleep(1)
#         print("show thread")

# def display():
#     for i in range(5):
#         time.sleep(1)
#         print("display thread")
# f1=Thread(target=show)
# f2=Thread(target=display)

# f1.start()
# f2.start()




# excuting same function in multiple threads
# def show():
#     for i in range(5):
#         time.sleep(1)
#         print("child thread")
# f1=Thread(target=show)
# f2=Thread(target=show)
# f3=Thread(target=show)
# f1.start()
# f2.start()
# f3.start()
