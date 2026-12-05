import re
import urllib,urllib.request

s="https://support.rediff.com/"
u=urllib.request.urlopen(s)
data=str(u.read())
title=re.findall("^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$", data)
for i in title:
    print(i)