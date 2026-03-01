s = input()
vowels = 'aeiou'
print({v: s.lower().count(v) for v in vowels if s.lower().count(v)})