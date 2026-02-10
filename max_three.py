# Input three numbers
num1 = int(input("Enter a number: "))
num2 = int(input("Enter a number: "))
num3 = int(input("Enter a number: "))

# Check which is the largest number 
if (num1 > num2) and (num1 > num3):
    max_num = num1
elif (num2 > num1) and (num2 > num3):
    max_num = num2
else:
    max_num = num3

print(f"The maximum number among {num1}, {num2} and {num3} is {max_num}")