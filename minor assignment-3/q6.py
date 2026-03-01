def is_palindrome(s):
 return s == s[::-1]
# Output:
print(is_palindrome("madam")) # True
print(is_palindrome("racecar")) # True
print(is_palindrome("hello")) # False