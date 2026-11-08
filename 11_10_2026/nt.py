from random import randint

Count = 0

for i in range(100000):
    Flips = []

    for j in range(100):
        if randint(0, 1) == 0:
            Flips.append('N')
        else:
            Flips.append('T')

    StreakN = 0
   # streakT = 0
    Streak = False

    for j in range(len(Flips)):
        if Flips[j] == 'N':
            StreakN += 1
        else:
            StreakN = 0

        if StreakN  == 6:
            Streak = True
            break

    if Streak:
        Count += 1


Perc1 = (Count / 10000) * 10
print(f"N streak is {Perc1}%")

Perc2 = (100 - Perc1)
print(f"T streak is {Perc2}%")

