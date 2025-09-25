
from arquivo_item import Item
from item_generico import ItemGenerico
from lista_de_compras import ListaDeCompras
def main():
    #ODO: Instanciar ListaDeCompras
    lista = ListaDeCompras()
    #ODO: Adicionar itens à lista de compras
    lista.adicionar_item(Item("Arroz", 2, 5.50))  # Encapsulamento: Criação de um item com atributos protegidos
    lista.adicionar_item(ItemGenerico("Feijão", 1, 7.20, "Grãos"))  # Herança: Item específico herdado da classe Item
    lista.adicionar_item(ItemGenerico("Açúcar", 3, 2.30, "Adoçantes"))
    lista.exibir_lista()
    #ODO: Mostrar o valor total da compra
    print("Total da compra: R$", lista.calcular_total_compra())
    # Polimorfismo: Uso de método comum para diferentes tipos de itens
main()