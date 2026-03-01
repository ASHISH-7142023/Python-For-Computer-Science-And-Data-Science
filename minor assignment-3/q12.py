from datetime import datetime, timedelta
def date_calculator(date_str, day, days_to_add):
 date = datetime.strptime(date_str, '%Y-%m-%d')
 new_date = date + timedelta(days=days_to_add)
 days = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
 start_idx = days.index(day)
 new_day_idx = (start_idx + days_to_add) % 7
 return new_date.strftime('%Y-%m-%d'), days[new_day_idx]
# Output:
new_date, new_day = date_calculator('2024-08-27', 'Tuesday', 5)
print(f"New date: {new_date}")
print(f"New day: {new_day}")