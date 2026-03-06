import re

a = input()

x = re.search("dog|cat", a)

if x:
    print("Yes")
else:
    print("No")