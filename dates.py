# dates.py

from datetime import datetime, timedelta

# Текущая дата и время
now = datetime.now()
print("Now:", now)

# Дата через 3 дня
future = now + timedelta(days=3)
print("After 3 days:", future)