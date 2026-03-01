def roman_to_int(s):
 roman = {'I':1, 'V':5, 'X':10, 'L':50, 'C':100, 'D':500, 'M':1000}
 total = 0
 prev = 0
 for c in s[::-1]:
  curr = roman[c]
 total += curr if curr >= prev else -curr
 prev = curr
 return total
# Output:
print(roman_to_int('XIV')) # 14
print(roman_to_int('III')) # 3
print(roman_to_int('IX')) # 9