class Mshahara:
    def __init__(self, jina, mshahara_wa_sasa, masaa_kazi):
        self.jina = jina
        self.mshahara_wa_sasa = mshahara_wa_sasa
        self.massaa_kasi = masaa_kazi

    def mshahara_wa_mwezi(self):
        return self.mshahara_wa_sasa * self.massaa_kasi * 30

mfanyakazi = Mshahara("john", 5000, 8)
print(f"Mshahara wa mwezi wa {mfanyakazi.jina} ni frb { mfanyakazi.mshahara_wa_mwezi()}.")  