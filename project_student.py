class mwanafunzi:
    _idadi_ya_mwanafunzi = 0

    def __init__(self, jina, umri, namba):
        self.jina = jina
        self.umri = umri
        self.namba = namba
        mwanafunzi._idadi_ya_mwanafunzi += 1

    def onyesha_taarifa(self):
        return f"Jina: {self.jina}, Umri: {self.umri}, Namba: {self.namba}"

    @classmethod
    def idadi_ya_mwanafunzi(cls):
        return f"Idadi ya wanafunzi: {cls._idadi_ya_mwanafunzi}"
    
    # setter method
    def badlisha_namba(self, namba_mpya):
        self.namba = namba_mpya
        # return f"Namba ya mwanafunzi {self.jina} imebadilishwa kuwa {self.namba}"

    # getter method
    def onesha_namba(self):
        return f"Namba ya mwanafunzi {self.jina} ni {self.namba}"
    
m1 = mwanafunzi("Ali", 22, "S123")
m2 = mwanafunzi("Aisha", 21, "B456")

print(m1.onyesha_taarifa())
print(m2.onyesha_taarifa())

 # class method inaitwa bila kuleta object
print(mwanafunzi.idadi_ya_mwanafunzi())

m1.badlisha_namba("S789")
print(m1.onesha_namba())
print(mwanafunzi.idadi_ya_mwanafunzi())