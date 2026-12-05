import re
f=open("mobile.txt","r")
f2=open("abc.txt",'w')
for every_line in f:
    l=re.findall('[7-9]\d{9}',every_line)
    if l!=None:
        for i in l:
            print(i)



f.close()