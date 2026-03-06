import re

p = re.compile(r"^\d+$")
a = input()

x = re.search(p, a)

if x:
    print("Match")
else:
    print("No match")