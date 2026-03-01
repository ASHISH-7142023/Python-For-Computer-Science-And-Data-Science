def can_form_palindrome(s):
 return sum(s.count(c) % 2 for c in set(s)) <= 1
# Output:
print(can_form_palindrome('aabb')) # True
print(can_form_palindrome('aab')) # True
print(can_form_palindrome('abc')) # False