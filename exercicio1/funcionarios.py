class Funcionario:
    def __init__(self, nome, cracha):
        self.nome = nome
        self.cracha = cracha
    def ponto(self):
        return f"Chegou no horário"
    def liga(self):
        return f"Ligou o pc"