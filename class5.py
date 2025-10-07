class BenkiAkaunti:
    def __init__(self, jina, salio):
        self.__jina = jina
        self.__salio = salio

    def angalia_salio(self):
        return f"Salio la akaunti ya {self.__jina} ni {self.__salio}."
    
    def weka_pesa(self, kiasi):
        if kiasi > 0:
            self.__salio += kiasi
            return f"Umeweka {kiasi} kwenye akaunti ya {self.__jina}."
        else:
            return "Kiasi kinachowekwa lazima kiwe chanya."
    
akaunt1 = BenkiAkaunti("Ali", 10000)
print(akaunt1.angalia_salio())
print(akaunt1.weka_pesa(5000))
print(akaunt1.angalia_salio())