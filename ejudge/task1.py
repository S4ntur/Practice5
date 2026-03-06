import re

a = input()
x = re.match("Hello", a)

if x:
    print("Yes")
else:
    print("No")