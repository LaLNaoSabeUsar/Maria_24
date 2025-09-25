from animal import Animal
class Gato(Animal):
    def __init__(self, raca, patas, cor):
        super().__init__(raca, patas)
        self.cor = cor
