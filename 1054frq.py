a = input("Enter a string: ")

for i in range(len(a)):
    c = a[i]
    b = 0
    if c in a[:i]:
        continue

    # Count frequency
    for j in range(len(a)):
        if a[j] == c:
            b += 1

    print(c, ":", b)


 



