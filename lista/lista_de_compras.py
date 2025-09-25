class ListaDeCompras:
    def __init__(self):
        # Encapsulamento: lista de itens privada
        self.itens = []
    def adicionar_item(self, item):
        # Abstração: apenas adiciona o item sem expor a implementação interna
        self.itens.append(item)
    def remover_item_por_nome(self,nome):
        for item in self.itens:
            if item.nome.lower() == nome.lower():
                self.itens.remove(item)
                print("Item removido com sucesso")

    def exibir_lista(self):
        for item in self.itens:
            # Polimorfismo: chamada ao método mostrar_dados que pode variar
            print(item.mostrar_dados())
    def calcular_total_compra(self):
        total = 0
        for item in self.itens:
            # Abstração: somar totais sem conhecer detalhes de cada item
            total += item.get_total()
        return total