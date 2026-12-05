import re

#match() finding in starting of given
s1=input("enter the main string:  ")
p=input("enter the pattern:  ")
matches=re.match(p,s1)
print(matches)
if matches!=None:
    print("match fount at start index: ",matches.start())
else:
    print("match not fount")

