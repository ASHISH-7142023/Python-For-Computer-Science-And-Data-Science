sentence = input().lower().split()
counts = {w: sentence.count(w) for w in set(sentence)}
print(len([v for v in counts.values() if v > 1]))