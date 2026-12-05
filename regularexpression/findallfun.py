import re
#findall([])
s1=input("enter the main string:  ")
p=input("enter the pattern to find:  ")
l=re.findall(p, s1, re.IGNORECASE)
print(l)