#from threading import *
from queue import *
#import time
#import random
q= PriorityQueue()
q.put("Python")
q.put("python")
q.put("rag")
q.put("Ri")
q.put("Ml")
q.put("llm")
while not q.empty():
    print("item consumed: ",q.get())




print("---------------------------------------------------")

##priority queue non-numerical data
q= PriorityQueue()
q.put((1,"python"))
q.put((8,"ai"))
q.put((88,"ml"))
q.put((10,"llm"))
q.put((5,"rag"))
while not q.empty():
    print("item consumed: ",q.get())





# #priority queue numerical data
# q= PriorityQueue()
# q.put(10)
# q.put(44)
# q.put(99)
# q.put(23)
# q.put(88)
# while not q.empty():
#     print("item consumed: ",q.get())

#lifo queue
# q= LifoQueue()
# q.put(10)
# q.put(44)
# q.put(23)
# q.put(88)
# while not q.empty():
#     print("item consumed: ",q.get())



#fifo queue
# q=Queue()
# q.put(10)
# q.put(44)
# q.put(23)
# q.put(88)
# while not q.empty():
#     print("item consumed: ",q.get())




#from threading import *
#from queue import *
#import time
#import random
# q=Queue()

# def producer():
#     while True:
#         item=random.randint(1,100)
#         print("producer produced item: ",item)
#         q.put(item)
#         print("producer gives notification")
#         time.sleep(5)

# def consumer():
#     while True:
#         print("consumer waiting for item")
#         print("consumer consumed item: ",q.get())
#         time.sleep(5)

# th1=Thread(target=producer)
# th2=Thread(target=consumer)
# th1.start()
# th2.start()