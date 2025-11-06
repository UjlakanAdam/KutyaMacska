import random

class Kutya:
    """Az osztály konstruktora"""
    """A konstruktor feladata, beállítsa a változok értékét."""
    """Az osztály változóit ADATTAG-nak hívjuk"""
    def __init__(self, nev, kor, nem):
        self.nev=nev
        self.kor=kor
        self.nem=nem
        self.evett=0 #itt tároljuk, hogy mennyit evett
        self.hol=random.randint(1, 10)

    """ha a kutya éhes akkor ugat! és akkor meg kell etetni"""
    """Minden osztály tud viselkedni valahogy.  A viselkedését, cselekedeteit aa TAGFÜGGVÉNYEK írják le."""

    def ugat_e(self):
        """akkor ugat, ha éhes, azaz az evett érték <5"""
        ugat=False
        if self.evett<5:
            ugat=True
        return ugat
    def etetes(self, adag):
        self.evett+=adag

    """legyen egy holvan metódusa, vélelen szám 1-10 kzött jelöli a helyét"""

    
    def holvan(self):
        self.hol=random.randint(1, 10)
        return self.hol
    
    

    




