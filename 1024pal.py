a = str(input("enter a string: "))
r = '' 

for i in a:
    r = i+r
if a == r :
        
        print("this string is palindrome")
else:
    print("not palindome string")   