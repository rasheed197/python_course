# format specifiers - format a value based on what flags are inserted
#                     Syntax - {value:flags}

#                     These are some format specifier and the order which they should be used
#                     -----------------------------------------------------------------------
#                     :< = left justify
#                     :> = right justify
#                     :^ = center align
#                     := = place the sign (+ or -) to leftmost position
#                     :+ = use a plus sign to indicate positive value
#                     :0number = allocate and zero pad that many spaces e.g :05
#                     : = insert a space before positive numbers
#                     :, = use comma as a thousand separator
#                     .(number)f = round to that many decimal places (fixed point)
#                     :(number) = allocate that many spaces


price1 = 3000.14159
price2 = -9870.65
price3 = 1200.34

print("3 decimal places")
print(f"Price 1 is ${price1:.3f}")
print(f"Price 2 is ${price2:.3f}")
print(f"Price 3 is ${price3:.3f}")
print()

print("allocate 10 spaces to the to the variable")
print(f"Price 1 is ${price1:10}")
print(f"Price 2 is ${price2:10}")
print(f"Price 3 is ${price3:10}")
print()

print("allocate 10 spaces and zero padding to the to the variable")
print(f"Price 1 is ${price1:010}")
print(f"Price 2 is ${price2:010}")
print(f"Price 3 is ${price3:010}")
print()

print("allocate 10 spaces to the to the variable then left justify")
print(f"Price 1 is ${price1:<10}")
print(f"Price 2 is ${price2:<10}")
print(f"Price 3 is ${price3:<10}")
print()

print("allocate 10 spaces to the to the variable then right justify")
print(f"Price 1 is ${price1:>10}")
print(f"Price 2 is ${price2:>10}")
print(f"Price 3 is ${price3:>10}")
print()

print("allocate 10 spaces to the to the variable then center align")
print(f"Price 1 is ${price1:^10}")
print(f"Price 2 is ${price2:^10}")
print(f"Price 3 is ${price3:^10}")
print()

print("use a plus sign to indicate positive value")
print(f"Price 1 is ${price1:+}")
print(f"Price 2 is ${price2:+}")
print(f"Price 3 is ${price3:+}")
print()

print("insert a space before positive numbers")
print(f"Price 1 is ${price1: }")
print(f"Price 2 is ${price2: }")
print(f"Price 3 is ${price3: }")
print()

print("use comma as a thousand separator")
print(f"Price 1 is ${price1:,}")
print(f"Price 2 is ${price2:,}")
print(f"Price 3 is ${price3:,}")
print()

print("Mix format spcifier: use comma as a thousand separator, use 2 decimal places, use plus sign")
print(f"Price 1 is ${price1:+,.2f}")
print(f"Price 2 is ${price2:+,.2f}")
print(f"Price 3 is ${price3:+,.2f}")
print()
