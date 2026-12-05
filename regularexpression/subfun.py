import re
#s=re.sun(oldstring,newstringreplase,mainstring)
#sub()  subn()
mainstring=input("enter the main string: ")
oldpattern=input("enter the old pattern: ")
newpattern=input("enter new pattern to replace: ")
s=re.subn(oldpattern,newpattern,mainstring,re.IGNORECASE)
print(s)