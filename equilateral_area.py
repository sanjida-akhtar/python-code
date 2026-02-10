# Import module
import math

# Input side of the equilateral triangle
side = float(input("Enter the side of a equilateral triangle: "))
# Calculate the area 
area = (math.sqrt(3)/4) * (side**2)
print(f"The area of the equilateral triangle is: {area:.2f}")