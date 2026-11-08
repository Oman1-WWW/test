
def main(number):
    if number % 5 == 0 and number % 4 == 0:
        print ('fizbus')
    elif number % 5 == 0:
        print ('fiz')
    elif number % 4 == 0:
        print ('buz')
    else:
        print('нечего')


while True:
    number = input("Введите номер ")
    if number.isdigit():
            number = int(number)
            main(number)
    elif number.lower() == "exit":
        break
    else:
        print("ввидите число!!!!")
