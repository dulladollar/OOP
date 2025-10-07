class Mwanafunzi:

    shule = ("lyce de ntahangwa ")

    def __init__(self, jina, umri):
        self.jina = jina 
        self.umri = umri

    # @decoreter
    @classmethod
    def badilisha_shule(cls, shule_mpya):
        cls.shule = shule_mpya

print(Mwanafunzi.shule)

Mwanafunzi.badilisha_shule(" lyce technique de ntahangwa")

print(Mwanafunzi.shule)