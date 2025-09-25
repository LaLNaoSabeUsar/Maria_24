from animal import Animal
from cachorro import Cachorro
from gato import Gato
from mamifero import Mamifero
cachorro_1 = Cachorro("pudlle", "4", "Bob")
gato_1 = Gato("siamês", "3", "laranja")
rap = Mamifero('Laranja', 'raposo ', 'macho')
print(cachorro_1.name)
print(cachorro_1.patas)
print(cachorro_1.raca)
print(cachorro_1.latir())
print(gato_1.raca)
print(gato_1.patas)
print(gato_1.cor)
print(rap.name)
