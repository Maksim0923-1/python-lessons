from datetime import date, timedelta

days = int(input())
birthday = date.today() + timedelta(days=days)
print(birthday.day, birthday.month)
