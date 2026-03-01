def greatest_digits(num):
 digits = sorted(set(str(num)), reverse=True)
 return ', '.join(digits[:3])
print(greatest_digits(6328)) # 8, 6, 3
print(greatest_digits(1111)) # 1
print(greatest_digits(123456)) # 6, 5, 4