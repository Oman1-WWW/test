import time
from random import randint, random
from time import sleep

WIDTH = 70
numbers = [0] * WIDTH

while True:


    for i in range(WIDTH):
        if random() < 0.02:
            numbers[i] = randint(4, 14)

        if numbers[i] == 0:
            print(" ", end="")

        else:
            print(randint(0, 1), end="")
            numbers[i] -= 1
    print()
    sleep(0.1)



#    print(''.join([str(j) for j in numbers]))