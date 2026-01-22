class Vehicle:
    def __init__(self, mark,model):
        self.mark = mark
        self.model = model
    
    def start(self):
        print(f"{self.mark} {self.model} starts engine")
    
class Car(Vehicle):
    
    
    def honkHonk(self):
        print("Beep Beep")
    

m = Car("Passat","DizĂl")
m.start()
m.honkHonk()

