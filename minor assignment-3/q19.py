def gcd(a, b):
 while b:
    a, b = b, a % b
 return a
# Output:
print(gcd(48, 18)) # 6
print(gcd(17, 13)) # 1
print(gcd(100, 25)) # 25