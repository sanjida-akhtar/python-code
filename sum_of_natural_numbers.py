# Program to find sum of natural numbers

num = int(input("Enter a number: "))

if num < 0:
    print("Enter a positive number")
else:
    sum = 0
    # Iterate until it comes to zero
    while(num > 0):
        sum += num
        num -=1
    print(f"The sum is {sum}")