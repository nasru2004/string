text = str(input("enter string: "))
upper = ""

for ch in text:
    if 'a' <= ch <= 'z':
        upper = upper + chr(ord(ch) - 32)
    else:
        upper = upper + ch
print("upper case string: ",upper)        