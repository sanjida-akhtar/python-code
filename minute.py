# Input minutes
minutes = float(input("Enter the minutes: "))
# Convert minutes into hours and minute
hours = minutes//60
minute = minutes % 60

print(f"{minutes} is equal to {hours} hours and {minute} minutes")