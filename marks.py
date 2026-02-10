# Input marks
bangla = float(input("Enter the marks in Bangla: "))
english = float(input("Enter the marks in English: "))
math = float(input("Enter the marks in Mathematics: "))
physics = float(input("Enter the marks in Physics: "))
chemistry = float(input("Enter the marks in Chemistry: "))

# Calculate total marks
total = bangla + english + math + physics + chemistry
# Calculate average marks
average = total / 5
# Calculate percentage marks
percentage = (total * 100)/ 500

print(f"Total marks: {total:.2f}\nAverage marks: {average:.2f}\nPercentage: {percentage:.2f}%")