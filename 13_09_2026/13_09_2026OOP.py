class Dog:
    color = "brown"
    legs = 4
    height = 0.1
    def woof(self):
        if self.height > 1:
            print ('Woof!!!')
        else:
            print ('woof')

lab = Dog()

print (lab.color)
print (lab.legs)
print (lab.height)
lab.woof()

lab.color = "yellow"
lab.height = 1.2

print (lab.color)
print (lab.legs)
print (lab.height)
lab.woof()