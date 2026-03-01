tlds = {'Canada': 'ca', 'United States': 'us', 'Mexico': 'mx'}
print('Canada' in tlds)
print('France' in tlds)
for k, v in tlds.items(): print(f"{k:<15} {v}")
tlds['Sweden'] = 'sw'
tlds['Sweden'] = 'se'
print({v: k for k, v in tlds.items()})