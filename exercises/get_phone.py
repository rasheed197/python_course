# generate phone number

def get_phone(country, area, first, last):
    return f"{country}-{area}-{first}-{last}"

phone_num = get_phone(country="234", area="905", first="678", last="4321")
print(phone_num)