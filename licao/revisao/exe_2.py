#crie a função listar_compras que exibe os itens numerados
def lista_compras(*args):
    for indice, item in enumerate(args,1):
        print(f"{indice} - {item}")
lista_compras("Bolacha", "Suco")

#crie a função maior_numero que retorna o maior valor
def maior_valor(*args):
    return max(args)
print(f"O Maior número da lista é {maior_valor(2,7,4,9,3,334,23,232)}")

#Crie a função descrever_animais que imprime uma frase para cada animal
from random import choice
def frase_animal(*args):
    adjetivos = ["feio", "fedido", "bonito", "alto", "louco"]
    for nome in args:
        print(f"O {nome} do animal é {choice(adjetivos)}")
frase_animal("Cavalo", "Porco", "Coelho", "Batata")

print("ola")
print("batata")