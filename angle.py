# Import module
import math

# Input two angles of a triangle
first_angle = float(input("Enter the first angle of the triangle: "))
second_angle = float(input("Enter the second angle of the triangle: "))

# Get the value of third angel by subtracting summation of two angles
third_angle = 180 - (first_angle + second_angle)

print(f"The third angle is: {str(third_angle)}")