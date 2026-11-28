# Version 2: Format event deadline using Python's datetime module
from datetime import date

event_title = input("Enter event title: ").strip()
year = int(input("Enter year: "))
month = int(input("Enter month: "))
day = int(input("Enter day: "))

# Create a date object
deadline = date(year, month, day)

# Format date components using strftime
formatted_event = " ".join(event_title.split()).upper()
formatted_date = deadline.strftime("%B %d, %Y").replace(" 0", " ")
month_name = deadline.strftime("%B")
weekday_name = deadline.strftime("%A")

# Display formatted output
print("\nFormatted Output:")
print(f"Event: {formatted_event}")
print(f"Date: {formatted_date}")
print(f"Year: {deadline.year}")
print(f"Month: {month_name}")
print(f"Day: {deadline.day}")
print(f"Weekday: {weekday_name}")
