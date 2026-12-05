#reverse check
import  re

#charector classes using shortcut 
#\s,\S  finding space/avoiding space
#\d,\D find digit/ avoiding digit
#\w,\W find only charatetor and digit / finding only special character
#. give all
s1=input("enter the main string:  ")
pattern=input("enter the pattern:  ")

matches=re.finditer(pattern,s1)
for match in matches:
    print("group: ",match.group())





#charecter classess 
# [abc]: it find the abc maching charector
# [^abc]: it avoid abc charector
#[a-z]
# [A-Z]
#[0-9]
#[a-zA-Z]
#[a-zA-Z0-9]
#[0-9]
# s1=input("enter the main string:  ")
# pattern=input("enter the pattern:  ")

# matches=re.finditer(pattern,s1)
# for match in matches:
#     print("group: ",match.group())

















#finditer() of re module
# p=input("enter the pattern:  ")
# s1=input("enter the main string:  ")

# matches=re.finditer(p,s1)
# count=0
# for match in matches:
#     print("start position: ",match.start())
#     print("group: ",match.group())
#     print("end position: ",match.end())
#     print("___________________________________________________________")
#     count+=1
# print("number of pattern occurence:", count)




#compile()/ finditer() use module
# p=input("enter the pattern:  ")
# s1=input("enter the main string:  ")
# pattern=re.compile(p)
# matches=pattern.finditer(s1)
# count=0
# for match in matches:
#     print("start position: ",match.start())
#     print("group: ",match.group())
#     print("end position: ",match.end())
#     print("___________________________________________________________")
#     count+=1
# print("number of pattern occurence:", count)






#1.complile() function is used to compile a regular expression pattern into a regular expression object, which can be used for matching using its match(), search() and other methods.
#finditer() function returns an iterator yielding match objects for all non-overlapping matches of the regular expression pattern in the string.

# pattern = re.compile("python")
# s1="python is easy to learn ,python is easy to understand"
# matches=pattern.finditer(s1)
# for match in matches:
#     print("start position: ",match.start())
#     print("group: ",match.group())
#     print("end position: ",match.end())
