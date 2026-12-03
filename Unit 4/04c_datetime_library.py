# Datetime library

from datetime import datetime, date

now = datetime.now()
print("Current date and time:", now)
print("Day:", now.day)
print("Month:", now.month)
print("Year:", now.year)

date1 = date(2026, 1, 1)
date2 = date.today()
difference = date2 - date1
print("Difference between dates:", difference.days, "days")
