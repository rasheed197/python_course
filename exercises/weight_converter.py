# 1kg = 2.205 pounds

weight = float(input("Enter your weight: "))
unit = input("Kilogram or Pounds? (K or L): ")

if unit == "K":
    weight = weight * 2.205
    print(f"Weight is {round(weight, 2)} Lbs.")
elif unit == "L":
    weight = weight / 2.205
    print(f"Weight is {round(weight, 2)} Kgs.")
else:
    print(f"{unit} is not valid")
