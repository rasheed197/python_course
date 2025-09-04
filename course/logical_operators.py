# Logical operators - are used to evaluate multiple expressions (or, and, not)
#                     or - Atleast one condition must be true
#                     and - both conditions must be true
#                     not - inverts the condition (not False = True, not True = False)

# 'or' Operator
# -------------
temp = 38
is_raining = False

if temp > 35 or temp < 0 or is_raining:
    print("The outdoor event is cancelled.")
else:
    print("The outdoor event is still on.")
    

# 'and' Operator
# --------------
# expression 'temp < 28 and temp > 0' can be shorten to '28 > temp > 0'
temp = 24
is_sunny = True

if temp >= 28 and is_sunny: # temp=30
    print("It is HOT outside.")
    print("It is SUNNY.")
elif temp < 0 and is_sunny: # temp=-3
    print("It is COLD outside.")
    print("It is SUNNY.")
elif 28 > temp > 0 and is_sunny: # temp=24
    print("It is WARM outside.")
    print("It is SUNNY.")
else:
    print("It is HOT outside.")
    

# 'not' Operator
# --------------
temp = -5
is_sunny = False

if temp >= 28 and not is_sunny: # temp=28
    print("It is HOT outside.")
    print("It is CLOUDY.")
elif 28 > temp > 0 and not is_sunny: # temp=25
    print("It is WARM outside.")
    print("It is CLOUDY.")
elif not(temp < 0 and is_sunny): # temp=-5
    print("It is COLD outside.")
    print("It is CLOUDY.")
else:
    print("It is HOT outside.")