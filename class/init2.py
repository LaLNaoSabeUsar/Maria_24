class Bolo:
  def __init__(self):
    self.nomePublic = "Você pode ver este nome"
    self._idadeProtected = "Você não deveria ver este dado"
    self.__rgPrivated = "Você não vai poder chamar este dado"
bolo_de_laranja = Bolo()
#print(bolo_de_laranja.nomePublic)
#print(bolo_de_laranja._idadeProtected)
#print(bolo_de_laranja.__rgPrivated)