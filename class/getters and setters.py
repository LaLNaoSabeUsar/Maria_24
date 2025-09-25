class Pessoa:#define a classe pessoa
    def __init__(self,nome,idade,cpf):# define a função e passa os metodos dela
        self.nome = nome
        self._idade = idade
        self.__cpf = cpf
    def get_nome(self):#chama o metodo que está escondido
        return self.nome #retorna o nome
    def set_nome(self, nome):#muda o que esta dentro
        self.nome =  nome
        return f'o nome foi alterado para {self.nome}'#muda o nome
    def get_cpf(self):
        return self.__cpf
    
p1=Pessoa("pedro", 16, 123345678) #passa os valores
print(p1.get_nome())
print(p1.set_nome(input("Digite o novo nome:")))