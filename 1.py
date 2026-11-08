name = input ("agent name: ").strip().lower();
ps = input("password: ");


if ps == "12345":
    print (f"welcome {name} in to the 'Chto To OS'")
    choi = input (f"choice app (write that name): calculator,  notepad: ")
    if choi == "calculator":
        cal1 = input ("choise, +, * or -, write youre desicion").strip().lower();
        cal2 = input ("number 1: ").strip().lower();
        cal3 = input ("number 2: ").strip().lower();
    if cal1 == "+":
        print(cal2 + cal3);
    if cal1 == "-":
        print(cal2 - cal3);
    if cal1 == "*":
        print(cal2 * cal3);
    if choi == "notepad":
        notepad = input ("notepad: ").strip().lower();
else:
    print(f"no, go out {name}")







#dmg = float(input("damege: "));
 #dmg = float(input("damege: "));
#    armor = float(input("armor %: "));
 #   final = dmg * (1 - armor / 100);

  #  if dmg <= 0 and armor >= 5:
   #     print("your lose, you're so weak");
    #else:
     #   print(f"result {final:.1f}");
   #armor = float(input("armor %: "));
  #  final = dmg * (1 - armor / 100);

   # if dmg <= 0 and armor >= 5:
    #    print("your lose, you're so weak");
    #else:
     #   print(f"result {final:.1f}");
