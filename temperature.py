# Input temperature 
temp = float(input("Enter the temperauter in centrigrade: "))

# Chcek for conditions and display corresponding messages
if temp < 0:
    print("freezing weather.")
elif temp > 0 and temp < 10:
    print("Very cold weather.")
elif temp >=10 and temp< 20:
    print("Cold weather.")
elif temp >= 20 and temp < 30:
    print("Normal in Temp.")
elif temp >= 30 and temp < 40:
    print("It's hot.")
else:
    print("It's very hot.")

