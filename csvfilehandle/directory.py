import os

print(os.getcwd())

#rename directory
os.rename("filehandaling","devidas1")


#remove directory
#single directory
# os.rmdir("devidas/abc/xyz")

#multiple directory
#os.removedirs("devidas/abc")  #remove all empty directory




#1 create directory
#os.mkdir("devidas")
#os.makedirs("devidas/abc/xyz")
#os.mkdir("py/yp")  error

# #2 change directory

# print(os.getcwd())
# print("___________________")
# os.chdir("C:\\html")
# print(os.getcwd())
# print("___________________")
# os.chdir("C:\\github_project\\python")
# print(os.getcwd())
# print("___________________")
# f=open("Employee.csv","r")
# data=f.read()   
# print(data)
# f.close()
