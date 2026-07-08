# Program Assignment No. 6
# Simple Corrosion Risk Assessment Program

print("Corrosion Risk Assessment")

humidity = float(input("Enter Relative Humidity (%): "))
temperature = float(input("Enter Temperature (°C): "))
ph = float(input("Enter pH Value: "))
salt = input("Is Salt Present? (Yes/No): ")

# Conditions
if humidity >= 80 and temperature >= 30 and ph < 7 and salt == "Yes":
    risk = "High"

elif (humidity >= 60 and temperature >= 25) or salt == "Yes":
    risk = "Moderate"

else:
    risk = "Low"

print("\n Result ")
print("Corrosion Risk :", risk)