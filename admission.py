# Input marks in mathematics, physics and chemistry
math = float(input("Enter the marks in Mathematics: "))
phy = float(input("Enter the marks in Physics: "))
che = float(input("Enter the marks in Chemistry: "))

# Add all marks
total = math + phy + che

# Check for conditions
if (math >= 65) and (phy >=55) and (che >= 50):
    print("The candidate is eligible for admission.")
elif total >= 150:
    print("The candidate is eligible for admission.")
elif (math + phy >= 140):
    print("The candidate is eligible for admission.")
else:
    print("The candidate is not eligible for admission.")