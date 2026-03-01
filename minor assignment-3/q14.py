def is_armstrong(n):
 digits = str(n)
 power = len(digits)
 return n == sum(int(d)**power for d in digits)
# Output:
print(is_armstrong(153)) # True
print(is_armstrong(1634)) # True
print(is_armstrong(123)) # False