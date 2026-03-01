def fibonacci(n):
 a, b = 0, 1
 for _ in range(n):
  a, b = b, a + b
 return a
# Output:
print(fibonacci(10)) # 55
print(fibonacci(5)) # 5
print(fibonacci(1)) # 1