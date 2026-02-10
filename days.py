# Input the number of days
days = int(input("Enter days: "))

# Convert days into years, weeks, and days
years = days // 365
weeks = (days % 365) // 7
day = days % 7
# Display results
print(f"{days} days are equivalent to {years} years, {weeks} weeks and {day} days")