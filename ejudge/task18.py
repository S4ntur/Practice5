import re

a = input()
b = input()
p = re.escape(b)

x = re.findall(p, a)
print(len(x))