percentage= int(input("Enter percentage:"))

if (percentage>=90):
    print("Grade A")
elif (percentage>=75 and percentage<=89):
    print("Grade B")
elif (percentage>=60 and percentage<=74):
    print("Grade C")
elif (percentage>=40 and percentage<=59):
    print("Grade D")
else:
    print("Fail")

