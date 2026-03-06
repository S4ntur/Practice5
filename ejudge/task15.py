import re

def rep(num):
    return num.group()*2

a = input()

x = re.sub(r"\d", rep, a)

print(x)