# Input principal, time and rate 
p = float(input("Enter the value of principal: "))
t = int(input("Enter the value of year: "))
r = int(input("Enter the value of rate: "))

# Calculate simple interest
simple_interest = (p * r * t) / 100
print(f"The simple interest is: {simple_interest:.2f}")