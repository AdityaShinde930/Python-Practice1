text=input("Enter the string: ")

count=0

for ch in text:
    if ch in "aeiouAEIOU":
        count=count+1

print("Total no of vowals: ",count)
