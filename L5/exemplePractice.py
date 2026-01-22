class Produs:
    TVA = 0.19

    def __init__(self, nume, pret):
        self.nume = nume
        self.pret = pret

    def pret_cu_TVA(self):
        return self.pret * (1 + Produs.TVA)
    
    def descriere(self):
        print(f"Produs: {self.nume}, Pret cu TVA : {self.pret_cu_TVA():.2f} lei")

pomelo = Produs("Pomelo", 20)

pomelo.descriere()
