#para cada str a seguir jose; jorge; maria; antonio; ana; julia; márcio; fernando; zelia
#Faça um programa para imprimir estes dados com os índices de cada um
str = ["jose", "jorge", "Maria", "Antonio", "Ana", "Julia", "Márcio", "Fernando", "Zelia"]
print(str)
nome = 0
for i in str:
    nome=nome+1
    print(nome,i)

#Faça um programa que o usuário digite um CPF (exemplo: 123.456.789-10) e o sistema valide se o primeiro
#digito verificador está correto (no caso do exemplo, o núumero 1 após o traço).
#Para validar este dígito verificador deve seguir os seguintes passo:
#1. Multiplicar cada número do CPF por um valor respectivo:

cpf = input("Digite seu cpf (somente números):")
dv = int(cpf[:9])
mult = 10
produto = 0
for numero in cpf:
    produto += int(numero) * (mult)
    mult -=1
produto = produto * 10
produto = produto % 11
print(produto)
if produto >= 9:
    produto = 0
else:
    produto = produto

if produto == dv:
    print("Cpf valido")
else:
    print("Cpf invalido")

# multi = 11
# produt = 0
# for numero in cpf:
#     produt += int(numero) * (multi)
#     mult -=1
# produt = produt * 10
# produt = produt % 11
# print(produt)
# if produt >= 9:
#     produt = 0
# else:
#     produt = produt
#
# if produt == dv:
#     print("Cpf valido")
# else:
#     print("Cpf invalido")


