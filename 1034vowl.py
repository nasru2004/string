a = str(input("enter a string: "))
r = 'aeiouAEIOU'
i = 0


for b in a:
    if b in r:
      i = i+1
print("number of vowels:",i)

