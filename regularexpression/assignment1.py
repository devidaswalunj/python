import re
import urllib,urllib.request

s="https://support.rediff.com/"
u=urllib.request.urlopen(s)
data=str(u.read())
title=re.findall("^[*.][.co.in]", data)
for i in title:
    print(i)