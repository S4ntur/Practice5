import re

a = input()

x = re.search(r"Name:\s*(.+),\s*Age:\s*(.+)", a)

print(x.group(1), x.group(2))