



#print ('hi dear customer!\npleas write float number')

#num = float(input("write number:\n"))

#num2 = int(num)

#if num.is_integer() or num == 0:
#    print('wrong info')

#else:
#    num3 = num-num2
#    res1 = num3 * 10
#    res2 = int(res1)

#    print('the result is ', res2)

#    print ("wrong input information")

#else:
#    res = str(num).split('.')[1]
#    print (res)


print ('hi dear customer!\npleas write float number')

while True:
    num = input("write number:\n")

    a, b, c = num

    nu1 = int(a)
    nu2 = int(b)
    nu3 = int(c)

    if num.isdigit() and len(num) == 3:
        if nu2 == (nu1 + nu3) / 2:
            print('интересное')
        else:
            print('скука')
    else:
        print("неверная форма записи")


