from random import choice
print('Hello dear player!\nIt is paper rock and scissors')

while True:
    print('If you want exit write "Exit"')

    choi = input('Choice paper, rock or scissors and write it: \n ')

    tir = ["paper", "rock", "scissors"]

    if choi == 'exit':
        break

    choice = choice(tir)

    print(choice, choi)

    if choi == 'paper' and choice == 'scissors':
        print("AI win")

    elif choi == 'paper' and choice == 'rock':
        print("You win")

    elif choi == 'scissors' and choice == 'paper':
        print("You win")

    elif choi == 'scissors' and choice == 'rock':
        print("AI win")

    elif choi == 'scissors' and choice == 'paper':
        print("You win")

    elif choi == 'rock' and choice == 'paper':
        print("AI win")

    elif choi == 'rock' and choice == 'scissors':
        print("You win")

    else:
        print("draw")

#--------------------------------------------------------------------------------------------
# while True:
#    num1 = int(input("write a number: "))
#    num2 = int(input("write a number: "))
#    num3 = str(input("write 'Exit' for stop\nwrite +, - or any other sign: "))
#
#    if num3 == "+":
#        print(num1 + num2)
#
#   elif num3 == "-":
#        print(num1 - num2)
#
#    elif num3 == "*":
#        print(num1 * num2)
#
#    elif num3 == "/":
#        print(num1 / num2)
#
#    elif num3.lower() == "exit":
#        break

