import re

a = input()
p = re.compile(r"\b\w+\b")
x = re.findall(p, a)
print(len(x))