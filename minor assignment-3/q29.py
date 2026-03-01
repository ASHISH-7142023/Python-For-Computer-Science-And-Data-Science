def is_perfect(n):
 return n == sum(i for i in range(1, n) if n % i == 0)
# Output:
print(is_perfect(6)) # True
print(is_perfect(28)) # True
print(is_perfect(12)) # False
print(is_perfect(496)) # True