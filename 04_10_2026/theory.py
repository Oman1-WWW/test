from random import choice, randint
from time import time

UsersBase = []
colour_to_numbers = {"black": [2, 4, 6, 8, 10, 11, 13, 15, 17, 20, 22, 24, 26,28, 29, 31, 33, 35], "red": [1, 3, 5, 7, 9, 12, 14, 16, 18, 19, 21, 23, 25, 27,30, 32, 34, 36], "green": [0]}
balance = 25
maining = [0.5, 0.8, 1, 1.5, 1.7, 2]

class Info:
    welcome = "Welcome to the online casino '💸ScamBet💸'"
    information = ' / Choise \n | ---🧑Account🧑 \n | ---💳Balance💳 \n | ---🎮Games🎮 \n \ ---Exit'
    win = "🤑 You Win 🤑"
    lose = "😞 You Lose 😞"
    cheacking = "\n Pleas regist"

class User:
    AccountCheacking = False
    reg = " Do you wanna regist? (Write Yes/No)"
    pas = " Write a password length then 4 symbols \n"
    incor = " Incorect password, try again"
    welcome = "\n --Welcome dear User--"
    OutOfAccount = " You cant playing without account，if you wanna regist write 'account' and regist"

    def registration(self):
        while True:
            PasAsk = input(self.pas)

            if len(PasAsk) <= 4:
                print(self.incor)
                continue

            if len(PasAsk) >= 5:
                UsersBase.append(PasAsk)
                print(self.welcome)
                self.AccountCheacking = True
                break

class Balance:
    def menu_balance(self):
        global balance
        while True:
            choose = input("/ ---Youre balance (write your answer) \n | ---Balance \n | ---Maining \n | ---Exit \n ")
            match choose.lower():

                    case 'exit':
                        break

                    case "balance":
                        print(balance)

                    case "maining":
                        start_time = time()
                        while True:
                            finish_time = time()
                            if finish_time-start_time >= 5:
                                Mained = choice(maining)
                                start_time = time()
                                balance += Mained
                                print('You mined ', Mained, ', now your balance is', balance)
                                finish = input(" Write 'Exit' for stopping maining \n")
                                if finish.lower() == "exit":
                                    break
                                else:
                                    continue



class Games:
    GamesWelcome = " 🎮 Welcome to the games 🎮\n"
    GamesChoising = "/ ---Choise the game (write your answer) \n | ---Roulette \n | ---Royal Jake \n | ---Exit \n "

    RouletteWelocme = " 🎡 Welcome to the Roulette 🎡\n"
    RouletteHowToPlay = " ❓ How to play ❓ \n First it is deposit \n Second it is bid \n Therd it is bid color \n --- Example --- \n 12 \n 5 \n Black \n Bid types: \n Straight Up (1 number), Split (2 numbers), Colourest (colour), Del two (count on 2)"
    RouletteNumberDep = " Write your deposit: \n"
    RouletteNumberBid = " Write your bid number: \n"
    RouletteColourBid = " Write your bid colour: \n"

    def roulette(self):
        global RouDep2, RouDep1, ChoiceColour, ChoiceNumber, RouNumBid, RouNumDep, balance, ChoiceNumber1, ChoiceNumber2, RouRes1, RouRes0, RouColourBid
        print(self.RouletteWelocme)
        print(self.RouletteHowToPlay)

        while True:
            RouDep = int(input(self.RouletteNumberDep))
            if (balance - RouDep) <= 0:
                print(" You havent enought money, pay or main more")
                break


            bid_type = input(' Choice your bid type: \n')

            match bid_type.lower():
                case "straight up":
                    RouNumBid = int(input(self.RouletteNumberBid))
                    if 0 <= RouNumBid <= 36:
                        ChoiceColour = choice(list(colour_to_numbers.keys()))
                        ChoiceNumber = choice(list(colour_to_numbers[ChoiceColour]))
                        if RouNumBid == ChoiceNumber:
                            RouRes = RouDep * 35
                            balance += RouRes
                            print(ChoiceColour, " ", ChoiceNumber)
                            print(info.win, "\n Now your balance is ", balance)

                        elif RouNumBid == ChoiceNumber == 0:
                            RouRes0 = RouDep * 45
                            balance += RouRes0
                            print(ChoiceColour, " ", ChoiceNumber)
                            print(info.win, "\n Now your balance is ", balance)

                        else:
                            balance -= RouDep
                            print(ChoiceColour, " ", ChoiceNumber)
                            print(info.lose, "\n Now your balance is ", balance)

                case "split":
                      RouDep1 = int(input(self.RouletteNumberDep))
                      RouDep2 = int(input(self.RouletteNumberDep))
                      if 0 <= RouDep1 and RouDep2 <= 36:
                          ChoiceNumber1 = choice(list(colour_to_numbers.values()))
                          ChoiceNumber2 = choice(list(colour_to_numbers.values()))
                          ChoiceNumber = choice(colour_to_numbers[ChoiceColour])
                          if RouDep1 == ChoiceNumber1 or RouDep1 == ChoiceNumber2 or RouDep2 == ChoiceNumber1 or RouDep2 == ChoiceNumber2:
                              RouRes1 = RouDep * 17
                              balance += RouRes1
                              print(ChoiceColour, " ", ChoiceNumber1, ' ', ChoiceNumber2)
                              print(info.win, "\n Now your balance is ", balance)

                          else:
                               balance -= RouDep1
                               print(ChoiceColour, " ", ChoiceNumber)
                               print(info.lose, "\n Now your balance is ", balance)

                case "colourest":
                    RouColourBid = input(self.RouletteColourBid)
                    if RouColourBid.lower() in colour_to_numbers.keys():
                        ChoiceColour = choice(list(colour_to_numbers.keys()))
                        ChoiceNumber = choice(colour_to_numbers[ChoiceColour])

                        if ChoiceColour == RouColourBid.lower:
                            RouRes2 = RouDep * 2
                            balance += RouRes2
                            print(ChoiceColour, " ", ChoiceNumber)
                            print(info.win, "\n Now your balance is ", balance)

                        if ChoiceColour == RouColourBid.lower == 'green':
                            RouRes2 = RouDep * 10
                            balance += RouRes2
                            print(ChoiceColour, " ", ChoiceNumber)
                            print(info.win, "\n Now your balance is ", balance)

                        else:
                            balance -= RouDep
                            print(ChoiceColour, " ", ChoiceNumber)
                            print(info.lose, "\n Now your balance is ", balance)

                case "del two":
                    ChoiceColour = choice(list(colour_to_numbers.keys()))
                    ChoiceNumber = choice(colour_to_numbers[ChoiceColour])
                    if ChoiceNumber // 2:
                        RouRes3 = RouDep * 2
                        balance += RouRes3
                        print(ChoiceColour, " ", ChoiceNumber)
                        print(info.win, "\n Now your balance is ", balance)

                    else:
                        balance -= RouDep
                        print(ChoiceColour, " ", ChoiceNumber)
                        print(info.lose, "\n Now your balance is ", balance)
                case "exit":
                    break


balik = Balance()
info = Info()
user = User()
games = Games()




while True:
    print(info.welcome)
    print(info.information)

    answer = input("\n Write your choise: \n")

    match answer.lower():
        case "balance":
                if not user.AccountCheacking:
                    print(user.OutOfAccount)
                else:
                    balik.maining()


        case "account":
            if not user.AccountCheacking:
                print(info.cheacking)
                print(user.reg)
                RegAnswer = input("🔑 Wanna reg 🔑: \n")


                if RegAnswer.lower() == "yes":
                    user.registration()

                elif RegAnswer.lower() == "no":
                    print(user.OutOfAccount)

        case "list":
            print(UsersBase)

        case "games":
            if not user.AccountCheacking:
                print(user.OutOfAccount)

            else:

                while True:
                    print(games.GamesWelcome)
                    GameAnswer = input(games.GamesChoising)

                    match GameAnswer.lower():
                        case "roulette":
                            games.roulette()

                        case "royal jake":
                            print('royal jake schto stop')

                        case "exit":
                            break
