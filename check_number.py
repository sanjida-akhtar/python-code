# Input  a number
num = int(input("Enter a number: "))

# check if the number is zero, positive or negative
if num == 0:
    print(f"{num} is zero.")
elif num > 0:
    print(f"{num} is a positive number.")
else:
    print(f"{num} is a negative number.")