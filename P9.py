a=int(input("Enter the first no:"))
b=int(input("Enter the second no:"))
c=int(input("Enter the third no:"))

if a>b>c:
    print("Greater no is",a)
elif b>c>a:
    print("Greater no is",b)
else:
    print("Greater no is",c)