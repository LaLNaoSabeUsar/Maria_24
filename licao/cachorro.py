from animal import Animal
class Cachorro(Animal):
    def __init__(self, raca, patas, name):
        super().__init__(raca, patas)
        self.name = name
    def latir(self):
        return f"Auau"
