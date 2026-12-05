import re

#a,a+,a*,a?,a{maxnumber},a{min,max}

s1=input("enter the main string:  ")
p=input("enter the pattern:  ")
matches=re.finditer(p,s1)
for match in matches:
    print(" Match group: ",match.group(), "----- ",match.start())
 