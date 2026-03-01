s = input()
print({c: s.count(c) for c in set(s)})