#search() =searching in give pattern in given string
import re
s1=input("enter the main string:  ")
p=input("enter the pattern:  ")
match=re.search(p,s1)
if match!=None:
    print("search fount at start index: ",match.start())
    print(match.group())
else:
    print("search not fount")

