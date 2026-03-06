import re

a = input()

x = re.findall("^[a-zA-Z].*[0-9]$", a)

if x:
    print("Yes")
else:
    print("No")