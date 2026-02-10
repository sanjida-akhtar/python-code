# Input three angles of a triangle
angle_a = float(input("Enter the value of angle A: "))
angle_b = float(input("Enter the value of angle B: "))
angle_c = float (input("Enter the value of angle C: "))

# Add all angles
total = angle_a + angle_b + angle_c

# Check if the total is 180 
if total == 180:
    print("Triangle is valid.")
else:
    print("Triangle is not valid.")