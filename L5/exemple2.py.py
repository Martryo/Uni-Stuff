
class ContBancar:
    banca = "Banca Nationala"

    def __init__(self, titular, sold=0): 
        self.titular = titular
        self.sold = sold

    def depune(self,suma): #Methoda de instanta
        self.sold += suma
        print(f"{suma} lei au fost depusi in contul lui {self.titular}")
    


    #Class method
    @classmethod
    def schimba_banca(cls, nume_now):
        cls.banca = nume_now
        print(f"Banca a fost chimbata in {cls.banca}")
    

    #Static method AKA public public static void 
    @staticmethod
    def curs_valutar(euro):
        return euro * 4.95

    
cont1 = ContBancar("Ana",100)
cont1.depune(50)
print(cont1.sold)

ContBancar.schimba_banca("Banca Gemini Pro")
print(ContBancar.banca)

print(ContBancar.curs_valutar(100))

print(cont1.banca)