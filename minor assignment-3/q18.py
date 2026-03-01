def is_anagram(s1, s2):
 s1_clean = s1.replace(' ', '').lower()
 s2_clean = s2.replace(' ', '').lower()
 return sorted(s1_clean) == sorted(s2_clean)
# Output:
print(is_anagram("listen", "silent")) # True
print(is_anagram("tom marvolo riddle", "i am lord voldemort")) # True
print(is_anagram("hello", "world")) # False