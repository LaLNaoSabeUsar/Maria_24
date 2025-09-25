class Dog:
   #atributos de objetos de classe
   species = 'mamifero'
   #metodo inicializador
   def __init__(self, name, age):
       self.name = name
       self.age = age
   #método de exemplo
   def description(self):
       return f'{self.name} tem {self.age} anos de idade e é um {self.species}.'

   #outro método
   def speak(self, sound):
       return f'{self.name} diz {sound}.'
#criando dois cachorros

meu_cachorro = Dog("Rex", 6)
seu_cachorro = Dog("Fido", 8)
#acessando atributos
print(meu_cachorro.description())
print(seu_cachorro.description())
#chamando métodos
print(meu_cachorro.speak("Au, Au"))
print(seu_cachorro.speak("Woof"))

print(meu_cachorro.species)
