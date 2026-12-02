import time
def double(numbers):
    for n in numbers:
        time.sleep(1)
        print("double of :",n*2)

def square(numbers):
    for n in numbers:
        time.sleep(1)
        print("square of :",n*n)
numbers=[1,2,3,4,5,6]
begintime=time.time()
double(numbers)
square(numbers)
endtime=time.time()
print("Total time taken: {}".format(endtime-begintime))