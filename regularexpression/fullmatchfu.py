import re

#it full mach of given 
s1=input("enter the main string:  ")
p=input("enter the pattern:  ")
match=re.fullmatch(p,s1)
print(match)
if match !=None:
    print("match fount at start index: ",match.start())
    print(match.group())
else:
    print("match not fount")

