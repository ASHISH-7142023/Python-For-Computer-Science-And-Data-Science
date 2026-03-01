def analyze_sets(l1, l2):
    s1, s2 = set(l1), set(l2)
    diff = s1 ^ s2
    res = [x*2 if x%2==0 else x+5 for x in diff]
    return sorted(res)