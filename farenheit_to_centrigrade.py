# Input temperature in farenheit
farenheit = float(input("Enter the temperatur in farenheit: "))
# Convert farenheit to centrigrade
centrigrade = (farenheit - 32)/ 9 * 5

print(f"{farenheit} degree farenheit is equal to {centrigrade} degree centrigrade.")