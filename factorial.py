# Python program to find the factorial

num = int(input("Enter a number: "))

factorial = 1

# Check if the number is positive, negative or zero
if num < 0:
    print("Factorial doesn't exist for negative number")
elif num == 0:
    print("The factorial of 0 is 1")
else:
    for i in range(1, num+1):
        factorial = factorial * i
    print(f"The factorial for {num} is {factorial}")