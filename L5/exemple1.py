class Student:
    university = "UGAL"
    

    def __init__(self, nume,varsta):
        self.varsta = varsta
        self.nume = nume
    

s1 = Student("Ana",21)
s1.grupa = "1043A"
print("Atribute de instanta: ", s1.__dict__)
print("Atribute de clasa: ", Student.__dict__)
print("Toate atributele si metodele:" , dir(s1) )

## obj.__dict__ returns a dictionary where instance variables live | doesnt show class specific methods vars only self.vars
## vars(obj) returns obj.__dict__
## Also .__dict__ is a mapping proxy (read only dictionary)

## Class.__dict__ looks inside class definition not the isntace, is sees Methods , class variables, Docstrings

## 