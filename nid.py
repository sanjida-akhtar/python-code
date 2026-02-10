# Input nationality and age
nationality = input("Are you a citizen of Bangladesh?: ").lower()
age = int(input("Enter your age: "))

# Check for eligibility for nid
if nationality == "yes" and age >= 18:
    print("You are eligible for NID card.")
else:
    print("You are not eligible for NID card.")