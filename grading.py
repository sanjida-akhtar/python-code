# Input marks
marks = int(input("Enter a mark: "))

# Check the marks and assign it to a grade
match marks:
    case x if 90<= x <=100:
        grade = "A"
    case x if 87<= x <=89:
        grade = "B+"
    case x if 84<= x <= 86:
        grade = "B"
    case x if 80<= x <= 83:
        grade = "B-"
    case x if 77 <= x <= 79:
        grade = "C+"
    case x if 74 <= x <= 76:
        grade = "C"
    case x if 70 <= x <= 73:
        grade = "C-"
    case x if 65 <= x <= 69:
        grade = "D+"
    case x if 60 <= x <= 64:
        grade = "D"
    case _:
        grade = "F"
print(f"{marks} is in {grade} grade.")

 

