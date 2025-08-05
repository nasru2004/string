a = str(input("enter a string: "))
b = ""

for i in a:
    if i not in b:
        b += i
print(b)        



