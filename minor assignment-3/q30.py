def product_of_digits(n):
 product = 1
 for d in str(n):
  product *= int(d)
 return product
# Output:
print(product_of_digits(123)) # 6
print(product_of_digits(45)) # 20
print(product_of_digits(100)) # 0
print(product_of_digits(789)) # 504