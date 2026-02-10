# Input principal, time , and rate 
p = float(input("Enter the value of principal: "))
t = float(input("Enter the value of year: "))
r = int(input("Enter the value of rate: "))
# Convert to percentage
r = r / 100

val = 1 + (r/12)
time = 12 * t
# Calculate amount 
amount = p * (val ** time)

# Calculate compound interest
compound_interest = amount - p

# Display result
print(f"Compound interest: {compound_interest:.2f}")