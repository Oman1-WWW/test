print ('Hello dear player!')
invent = []
while True:
    info = input ('Choose\n(if you wanna choise write right/left word)\ninventory ---> invent\nfight ---> battle\nWrite hear: ')

    if info == 'invent':
        item = input('1 ---> watch inventory\n2 ---> add\n3 ---> exit\nWrite hear: ')

        if item.lower() == '3':
            break
        elif item.lower() == '2':
            itemadd = input('item name: ')
            invent.append(itemadd)
        elif item.lower() == '1':
            for i, it in enumerate(invent, 1):
                print(invent)

    elif info.lower() == 'battle':
        print ('Now it doesnt worck')

