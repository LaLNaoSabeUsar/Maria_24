#Crie uma função que receba um nome, separe as 4 primeras letras e complete com a palavra mon
def nomemon(nome):
    inicio= nome[:4] + "mon"
    return inicio
print(nomemon(input("Digite seu nome:")))

#Crie uma função que receba um nome completo, a função irá criar um codinome que irá utilizar as
#3 primeiras letras do primeiro nome e as 3 últimas do último nome.
def nome_trocado():
    nome = input("digite seu primeiro nome:")
    sobrenome = input("Digite seu sobrenome:")
    codinome = nome[:3]  + sobrenome [-3:]
    print(" o codinome é :", codinome)
nome_trocado()

#Crie uma função que receba um texto e retorne com as seguintes alterações
#letra A -> 4
#Letra B -> 8
#Letra E -> 3
#Letra I -> 1
#Letra O -> 0
#Letra T -> 7
def troca_letra(texto):
    texto = texto.upper()
    texto = texto.replace("A","4")
    texto = texto.replace("B","8")
    texto = texto.replace("E","3")
    texto = texto.replace("I","1")
    texto = texto.replace("O","0")
    texto = texto.replace("T","7")
    return texto

print(troca_letra("Arroz"))

#função que inverta a palavra

def inverteTexto(texto):
    texto = texto.split()
    novo_texto = ''
    for palavra in texto:
        novo_texto += (palavra[::-1]+" ")
    return novo_texto
print(inverteTexto("Olá mundo"))

