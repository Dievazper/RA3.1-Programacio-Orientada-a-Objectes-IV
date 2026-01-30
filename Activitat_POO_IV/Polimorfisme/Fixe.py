from Polimorfisme.Empleat import Empleat

class Fixe(Empleat):
    def __init__(self, sou_fixe, complements):
        self.sou_fixe = sou_fixe
        self.complements = complements

    def calcular_sou(self):
        return self.sou_fixe + self.complements
