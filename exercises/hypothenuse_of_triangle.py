# Hypothenuse of a right-angled triangle = √(a² + b²)

import math

a = float(input("Enter side A: "))
b = float(input("Enter side B: "))

hypothenuse = math.sqrt(pow(a, 2) + pow(b, 2))

print(f"The hypothenuse is {round(hypothenuse, 2)}")