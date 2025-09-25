# def exibir_dados(**kwargs):
#     print(kwargs)
#
# exibir_dados(nome = "Carlos", idade = 30, cidade = "São Paulo" )
#
# def ficha_aluno(**kwargs):
#     for chave,valor in kwargs.items():
#         print(f'{chave}:{valor}')
# ficha_aluno(nome='ana',idade=17,curso='matematica')
#
# def configurar_usuario(**kwargs):
#     print("Configurações aplicadas:")
#     for chave,valor in opcoes.items():
#         print(f'{chave}={chave}')
# configurar_usuario(tema='esucro', fonte='arial', idioma='pt')
#função que exiba um nome, idade e informações extras

def usuario(**kwargs):
    for chave,valor in kwargs.items():
        print(f'{chave}={valor}')
usuario(nome = 'duda', idade = 16, informações = ' ama curintia')

 #função que detalha o produto e exiba outras caracteristicas
def produtos(**kwargs):
    for chave,valor in kwargs.items():
        print(f'{chave}={valor}')
produtos(nome = 'sabao', tipo = "pó", informações = 'marca X')
#função que exiba uma mensagem personalixzada que exiba uma frase com cliente, cidade e data
def mensagem_personalizada(**kwargs):
    print("amo sua mãe")
    for chave,valor in kwargs.items():
        print(f'{chave}={valor}')
mensagem_personalizada(nome = "gabi", local= "osasco", data= "14 de maio de 2025")
