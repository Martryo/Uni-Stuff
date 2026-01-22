class A:
    def metoda_a(self):
        print("Metoda din A")
    
class B:
    def metoda_b(self):
        print("Metoda din B")

class C(A,B):
    pass

a = A()
b = B()
c = C()

a.metoda_a()
b.metoda_b()
c.metoda_a()
c.metoda_b()