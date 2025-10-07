# Encapsulation = gisi ya kuficha data

# Access Modifiers = ulinzi wa data   /   # Getter & setter

# .pubblic   (Public: Hakuna underscorre( )mbeleya jina )
# .privete   (Protected: Underscore moja(_)mbele ya jina )
# .protected (Private: Underscore mbili(__)mbele ya jina )
class Mwanafunzi:
    def __init__(self,jina,umri):
        self.__jina = jina
        self.__umri = umri

    # Getter method
    def pata_jina(self):
        return self.__jina

    # setter method
    def weka_jina(self, jina_jipya):
        self.__jina = jina_jipya

    
m1 = Mwanafunzi("Amina", 21)
print(m1.pata_jina())
m1.weka_jina("Fatuma")

print(m1.pata_jina())