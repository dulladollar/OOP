# istance_method
class Mwanafunzi:
    def __init__(self, jina, umri, chuo):
        self.jina = jina 
        self.umri = umri
        self.chuo = chuo 

    # method
    def taja_taarifa(self):
        return f"naitwa {self.jina}, nina umri wa miyaka {self.umri} na ninasoma katika chuo cha {self.chuo}."

    #method inatakayo ongeza umri wa mwanafunzi
    def ongeza_umri(self, miaka):
        self.umri += miaka

m1 = Mwanafunzi("Ali", 22, "shata")
m2 = Mwanafunzi("aisha", 21, "boston")

print(m1.taja_taarifa())

m1.ongeza_umri(2)

print(m1.taja_taarifa())
