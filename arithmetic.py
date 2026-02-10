# Function to perform addition
def add(x, y):
    return x + y
# Perform subtraction
def subtract(x, y):
    return x - y
# Perform multiplication
def multiplication(x,y):
    return x * y
# Perform division
def divide(x, y):
    return x / y

# Input two numbers
num1 = float(input("Enter a number: "))
num2 = float(input("Enter a number: "))

# Display results
print(f"Addition: {add(num1, num2)}")
print(f"Subtraction: {subtract(num1, num2)}")
print(f"Multiplication: {multiplication (num1, num2)}")
print(f"Division: {divide(num1, num2)}")

