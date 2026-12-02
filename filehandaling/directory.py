import os

print(os.getcwd())

for dirpath,dirname, filenames in os.walk("."):
    print("Current Path:", dirpath)
    print("Directories:", dirname)
    print("Files:", filenames)
    print()



#copy

#os.popen("copy C:\\github_project\\python\\filehandaling\\devidas1 C:\\github_project\\python\\filehandaling\\devidas2")



#list directory
#given path 
#print(os.listdir("."))
#print(os.listdir("C:\\github_project\\python\\function"))


#rename directory
#os.rename("devidas1" ,"filehandaling")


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
