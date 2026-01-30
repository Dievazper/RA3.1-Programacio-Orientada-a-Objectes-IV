from Polimorfisme.Empleat import Empleat

class Autonom(Empleat):
    def __init__(self, hores_treballades, preu_hora):
        self.hores_treballades = hores_treballades
        self.preu_hora = preu_hora

    def calcular_sou(self):
        return self.hores_treballades * self.preu_hora
