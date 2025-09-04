import datetime

future_datetime = datetime.datetime(2030, 1, 2, 12, 30, 1) # year, month, day, HRS, MINS, SECS

date = datetime.date(2025, 1, 2) # year, month, day
print(date)

today = datetime.date.today()
print(today)

time = datetime.time(12, 30, 0) # HRS, MINS, SECS
print(time)

now = datetime.datetime.now()
print(now)

now = now.strftime("%H:%M:%S %m-%d-%Y")
print(now)

# Format specifier
# -----------------
# %H - Hour
# %M - Minute
# %S - Second
# %m - month
# %d - day
# %Y - Year

# For more format specifier visit https://www.w3schools.com/python/python_datetime.asp

target_datetime = datetime.datetime(2030, 1, 2, 12, 30, 1)
current_datetime = datetime.datetime.now()

if target_datetime < current_datetime:
    print("Target date has passed")
else:
    print("Target date has NOT passed")
