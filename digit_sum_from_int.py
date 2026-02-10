# Function to get sum of digits

def getSum(num):
    sum = 0
    for digit in str(num):
        sum += int(digit)
    return sum

# Input a number
num = int(input("Enter a number: "))
# Display the result
print(getSum(num))