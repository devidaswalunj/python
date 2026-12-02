import pickle


#1.writing object to file
class Employee():
    def __init__(self,name,age,salary):
        self.name=name
        self.age=age
        self.salary=salary
    def display(self):
        print("name : ",self.name)
        print("age : ", self.age)
        print("salary : ",self.salary)

f=open("emp.text","wb")
n=int(input("enter how many employee data to be insert: "))
for i in range(n):
    name=input("enter employee name: ")
    age=int(input("enter employee age: "))
    salary=int(input("enter employee salary"))
    e=Employee(name,age,salary)
    pickle.dump(e,f)
    f.close()

# f=open("emp.text","rb")
# e=pickle.load(f)
# print(e)
# f.close()
# e.display()


#2
# f=open("emp.text","rb")
# e=pickle.load(f)
# print(e)
# f.close()
# e.display()















#1
# f=open("emp.text", "wb")
# pickle.dump(e,f)
# f.close()