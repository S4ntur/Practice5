import re

# #1
# a = input()
# x = re.search(r"ab*", a)
# print(x)

#2
# a = input()
# x = re.search(r"ab{2,3}$", a)
# print(x)

#3
# a = input()
# x = re.search(r"[a-z]+_[a-z]+$", a)
# print(x)

#4
# a = input()
# x = re.search(r"[A-Z][a-z]+", a)
# print(x)

#5
# a = input()
# x = re.search(r"a.+b$", a)
# print(x)

#6
# a = input()
# x = re.sub(r"\s|,|\.", ":", a)
# print(x)

#7
# def func(match):
#     return match.group(1).upper()

# a = input()
# x = re.sub(r"_([a-z])", func, a)
# print(x)

#8
# a = input()
# x = re.split(r"(?=[A-Z])", a)
# for i in x:
#     if i:
#         print(i, end=' ')

#9
# a = input()
# x = re.sub(r"(?<!^)(?=[A-Z])", " ", a)
# print(x)

#10
# a = input()
# x = re.sub(r"(?<!^)(?=[A-Z])", "_", a)
# print(x)