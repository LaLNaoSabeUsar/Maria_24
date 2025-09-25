from arquivo_item import Item
class ItemGenerico(Item):
    def __init__(self, nome, quantidade, preco_unitario, categoria):
        # Herança: chamada ao construtor da classe pai
        super().__init__(nome, quantidade, preco_unitario)
        self.categoria = categoria
    def mostrar_dados(self):
        # Polimorfismo: Sobrescrever método da classe pai
        total = self.get_total()
        return( f"Categoria:{self.categoria}, Item: {self.nome}, Quantidade:{self.quantidade}, Preço Unitário: R${self.preco_unitario:.2f},Total: R${total:.2f}")