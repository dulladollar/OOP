class Mwanafunzi:
    # public variable
    def __init__(self, jina, umri, chuo):
        self.jina = jina 
        self.umri = umri
        self.chuo = chuo 

m1 = Mwanafunzi("Ali", 22, "shata") # kuteza OBJECT
m2 = Mwanafunzi("aisha", 21, "boston")

print(f"{m1.jina} ana miaka {m1.umri} na anasoma {m1.chuo}")
print(f"{m2.jina} ana miaka {m2.umri} na anasoma {m2.chuo}")