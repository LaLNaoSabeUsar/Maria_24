from funcionarios import Funcionario
class Gerente(Funcionario):
    def __init__(self, nome, cracha, salario):
        super().__init__(nome, cracha)
        self.salario = salario
