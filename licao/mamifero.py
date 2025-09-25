from cachorro import Cachorro
from gato import Gato

class Mamifero (Cachorro, Gato):
    def __init__(self, cor, name, sexo):
        super(Mamifero, self).__init__(cor, name)
        self.sexo = sexo



