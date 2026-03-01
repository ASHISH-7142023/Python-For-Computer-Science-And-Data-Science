import random
wins, losses = {}, {}
for _ in range(1000000):
    d1, d2 = random.randint(1,6), random.randint(1,6)
    total = d1 + d2
    roll = 1
    if total in (7, 11):
        wins[roll] = wins.get(roll,0)+1
    elif total in (2,3,12):
        losses[roll] = losses.get(roll,0)+1
    else:
        point = total
        roll +=1
        while True:
            new = random.randint(1,6)+random.randint(1,6)
            if new == point:
                wins[roll] = wins.get(roll,0)+1
                break
            elif new ==7:
                losses[roll] = losses.get(roll,0)+1
                break
            else: roll +=1