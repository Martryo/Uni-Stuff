class Animal:
    
    def talk(self):
        print("generic")
    

class Canine(Animal):
    def talk(self):
        print("Woof-Woof")


a = Animal()
b = Canine()
a.talk()
b.talk()