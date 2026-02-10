# Input n 
n = int(input("Enter a number: "))

# Calculate the sum of even numbers between 1 and n
total = 0
for i in range(2, n, 2):
    total += i
print(f"Sum of even numbers: {total}")