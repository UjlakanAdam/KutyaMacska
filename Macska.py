import random

class Macska:
    def __init__(self, nev,):
        self.nev=nev
        self.hol=random.randint(1, 10)

    
    def holvan(self):
        self.hol=random.randint(1, 10)
        return self.hol
    
    def nyavog(self, poz):
        if abs(self.hol-poz)<3:
            nyavog=True
        return nyavog

    