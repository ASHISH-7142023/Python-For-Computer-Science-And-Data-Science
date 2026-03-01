def days_in_month(month):
 months = {
 'january': 31, 'february': '28/29', 'march': 31, 'april': 30,
 'may': 31, 'june': 30, 'july': 31, 'august': 31,
 'september': 30, 'october': 31, 'november': 30, 'december': 31
 }
 return months.get(month.lower(), "Invalid month")
# Output:
print(days_in_month('February')) # 28/29
print(days_in_month('April')) # 30
print(days_in_month('January')) # 31