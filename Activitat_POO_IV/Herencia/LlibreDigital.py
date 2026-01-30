from Herencia.Llibre import Llibre

class LlibreDigital(Llibre):
    def __init__(self, titol, autor, format_fitxer):
        super().__init__(titol, autor)
        self.format_fitxer = format_fitxer

    def mostrar_info(self):
        super().mostrar_info()
        print(f"Format: {self.format_fitxer}")
