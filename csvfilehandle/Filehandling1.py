#9.zipping and unzipping
from zipfile import *

#b.unzipping files
f=ZipFile("Myzipfiles.zip","r",ZIP_STORED)

# l=f.namelist()
# print(l[0])
# fname=l[0]
# f1=open(fname,"r")
# data=f1.read()
# print(data)
# f1.close()
#f.close()


# print(f.namelist())
# for file in f.namelist():
#     print(file)
# f.close()


#a.creating zipfile
# f=ZipFile("Myzipfiles.zip","w",ZIP_DEFLATED)
# f.write("Test1.txt")
# f.write("Test2.txt")
# f.write("Second.py")
# f.close()




#8 binary data (images,video,audio...etc)
# f1=open("pune.jpg","rb")
# f2=open("pune2.jpg","wb")
# img=f1.read()
# f2.write(img)
# f1.close()
# f2.close()

#7.isfile()
# import os
# fname=input("Enter File name:")
# if os.path.exists(fname):
#     f=open(fname,"r")
#     data=f.read()
#     print(data)
#     f.close()
# else:
#     print("File does not exist")
#
# #6.w+ r+ a+
#
# # f=open("Test1.txt","a+")
# # f.write("\nPython is easy")
# # f.seek(10)
# # data=f.read()
# # print(data)
# # f.close()
#
#

# f=open("Test1.txt","w+")
# data=f.read()
# print(data)
# f.write("How are you\n")
# f.write("hi\n")
# f.seek(0)
# data=f.read()
# print(data)
# f.close()

# f=open("Test1.txt","r+")
# f.write("Python")
# data=f.read()
# print(data)
# f.write("End of reading")
# f.close()


#5.tell(),seek()
# f=open("Test1.txt","r")
# print(f.tell())
# data=f.read(4)
# print(data)
# print(f.tell())
# print("________________________________")
# data=f.read(10)
# print(data)
# print("------------------------")
# f.seek(0)
# data=f.read(10)
# print(data)
# f.close()

#4.with statement

# with open("Test1.txt","r") as f:
#     data=f.read()
#     print(data)
#     print("is file closed:",f.closed)
#
# print("is file closed:",f.closed)
# print("end of file")

#3.read(),read(n),readline(),readlines()
# f=open("Test1.txt","r")
# lines=f.readlines()
# print(lines)
# print(lines[2])

# line=f.readline()
# print(line)

# data=f.read(4)
# print(data)
# data=f.read(4)
# print(data)

# data=f.read()
# print(data)
#f.close()

#2.append
# f=open("Test1.txt","a")
# f.write("\nWhere are you")
# f.write("\nI'm at the market")
# #f.read()
# f.close()



#1.Write mode  -write() writable()


# l1=["Python\n","Java\n","Da\n"]
# f=open("ListFile.txt","w")
# f.writelines(l1)
# f.close()



# f=open("Test1.txt","w")
# #f.write("Hello World\n")
# #f.write("Good afternoon")
# f.write("How are you")
# #f.read() error
# f.close()



#properties of file object


# f=open("Test1.txt","w")
# print("Name of file:",f.name)
# print("Mode:",f.mode)
# print("Is the file for reading:",f.readable())
# print("Is the file for writing:",f.writable())
# print("Is file closed:",f.closed)
# f.close()
# print("_______________")
# print("Is file closed:",f.closed)



# f=open("Test2.txt","x")
# f.close()


# f=open("Test1.txt","w")
# f.write("Hello everyone\n")
# f.write("How are you")
#
# f.close()

# f=open("Test1.txt","r")
# f.close()