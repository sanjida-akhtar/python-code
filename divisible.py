# Input a number
num = int(input("Enter a number: "))

# Chcek if the number is divisible by 5 or 11 or not
if (num % 5 == 0) or (num % 11 == 0):
    print(f"{num} is divisible by 5 or 11.")
else:
    print(f"{num} is not divisible by 5 or 11")