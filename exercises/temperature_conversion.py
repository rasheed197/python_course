# (C x 9/5) + 32 = F

unit = input("Unit of temperature (C/F): ")
temp = float(input("Enter the temperature: "))

if unit == "C":
    temp = (temp * 9/5) + 32
    print(f"Temperature in Fahrenheit is: {round(temp, 1)}°F")
elif unit == "F":
    temp = (temp - 32) / (9/5)
    print(f"Temperature in Celcius is: {round(temp, 1)}°C")
else:
    print(f"{unit} is not valid")