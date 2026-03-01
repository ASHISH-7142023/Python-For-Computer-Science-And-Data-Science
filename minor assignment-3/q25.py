def are_coprime(a, b):
 while b:
   a, b = b, a % b
 return a == 1
# Output:
print(are_coprime(15, 28)) # True
print(are_coprime(15, 25)) # False
print(are_coprime(7, 13)) # True