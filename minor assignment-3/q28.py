def shift_letters(s):
 result = []
 for c in s:
    if 'a' <= c <= 'z': # Only process lowercase letters
     if c == 'z':
        result.append('a')
    else:
        result.append(chr(ord(c) + 1))
 else:
  result.append(c)
 return ''.join(result)
# Output:
print(shift_letters("python")) # qzuipo
print(shift_letters("pythonzabc")) # qzuipoabcd
print(shift_letters("abcxyz")) # bcdyza