class Angajat :
    def __init__(self,nume,salariu):
        self.nume = nume
        self.salariu = salariu
    
    def info(self):
        print(f"Angajat : {self.nume}, Salariu : {self.salariu}")


class Manager(Angajat):
    def __init__(self, nume, salariu,pozitie):
        super().__init__(nume, salariu)
        self.pozitie = pozitie
    
    def info(self):
        print(f"Angajat : {self.nume}, Salariu : {self.salariu}, Pozitie : {self.pozitie}")

m = Manager("Madeline", 100, "DevOpsManager")
m.info()