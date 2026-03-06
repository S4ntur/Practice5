import re

a = input()

x = re.findall("[0-9]", a)

for num in x:
    print(num, end=' ')