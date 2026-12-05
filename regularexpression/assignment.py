import re
user=input("enter the mobile number")
#matches=re.fullmatch('[6-9]\d{9}',user)
matches=re.fullmatch('[6-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]{9}',user)
if matches!=None:
    print("valid")
else:
    print("not valid")

