# Import module
import math

# Input radius
radius = float(input("Enter the radius of a circle: "))
# Calculate perimeter and area of a circle
perimeter = 2 * math.pi * radius
area = math.pi * (radius**2)

# Display the results
print(f"The perimeter of the circle is: {perimeter:.2f}")
print(f"The area of the circle is: {area:.2f}")