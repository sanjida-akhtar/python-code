# Input two numbers
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

# Check for greater number
if num1 > num2:
    maximum = num1
else:
    maximum = num2

print(f"The maximum number is: {maximum}")