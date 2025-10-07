"""This article is about passing on of property or other rights
 or obligations after a person's death"""

# parent class (mzazi) class
class mtu():
    def __init__(self, jina, umri):
        self.jina = jina
        self.umri = umri

    def onyesha_taarifa(self):
        return f"Jina: {self.jina}, Umri: {self.umri}"

# subclass # child class (mwana) # class ambayo inarithi properties na methods za class mtu
class mwanafunzi(mtu):
    def __init__(self, jina, umri, chuo):
        # constructor 
        super().__init__(jina, umri) # inaitisha constructor ya class mzazi
        self.chuo = chuo

    # overriding method (kufanya upya method) yi itarudilia taarifa zote za mtu na mwanafunzi
    def onyesha_taarifa(self):
        # return f"{super().onyesha_taarifa()}"+ f", Chuo: {self.chuo}"
        return f"Jina: {self.jina}, Umri: {self.umri}, Chuo: {self.chuo}"
    
m1 = mwanafunzi("Amina", 21, "Boston")
m2 = mwanafunzi("Ali", 22, "Shata")

print(m1.onyesha_taarifa())
print(m2.onyesha_taarifa())
