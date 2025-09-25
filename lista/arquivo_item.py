
class Item:
    def __init__(self, nome, quantidade, preco_unitario):
        # Encapsulamento: atributos
        self.nome = nome
        self.quantidade = quantidade
        self.preco_unitario = preco_unitario

    def get_total(self):
    #Abstração: lógica de cálculo separada da interface de uso
        return self.quantidade * self.preco_unitario
    def mostrar_dados(self): #Polimorfismo: método que pode ser sobrescrito
         total = self.get_total()
         return f"Item:{self.nome}, Quantidade: {self.quantidade}, Preço Unitário:R${self.preco_unitario: .2f}, Total: R${total: .2f}"
