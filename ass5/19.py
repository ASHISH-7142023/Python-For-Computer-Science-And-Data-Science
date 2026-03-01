def unique_pairs(words):
    res = set()
    for i in range(len(words)):
        for j in range(i+1, len(words)):
            w1, w2 = words[i].lower(), words[j].lower()
            if len(w1)>3 and len(w2)>3 and not set(w1)&set(w2):
                res.add(tuple(sorted((w1, w2))))
    return res