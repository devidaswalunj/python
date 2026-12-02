import csv
f=open("Employee.csv","r")
reader=csv.reader(f)
data=list(reader)
print(data)
for row in data:
    for x in row:
        print(x)
    print()
    #print(data[0],":",data[1],":",data[2]) 
f.close()



#4..
# f=open("countries.csv","r")
# r=csv.DictReader(f)
# for data in r:
#     #print(data)
#     print(data["country"],":",data["capital"])
# f.close()


#3
# f=open("countries.csv","w",newline="")
# myfiled=["country","capital"]
# #w=csv.DictWriter(f,fieldnames=["country","capital"])
# w=csv.DictWriter(f,fieldnames=myfiled)
# w.writeheader()
# w.writerow({"country":"India","capital":"New Delhi"})
# w.writerow({"country":"USA","capital":"Washington DC"})
# f.close()

#2..
# f=open("Employee.csv","w",newline="")
# w=csv.writer(f)
# w.writerow(["empid","ename","salary"])
# n=int(input("how many employees recoreds insert ?: "))
# for i in range(n):
#     empid=input("Enter employee id:")
#     ename=input("Enter employee name:")
#     salary=input("Enter employee salary:")
#     w.writerow([empid,ename,salary])
# f.close()




#1..
# f=open("Employee.csv","w",newline="")
# w=csv.write(f)
# w.write(["empid","ename","salary"])
# w.write(["101","John","5000"])
#w.write(["102","Smith","6000"])
# f.close()