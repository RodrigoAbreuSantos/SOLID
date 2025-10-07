class ItemPedido:
    def __init__(self, nome: str, preco: float, quantidade: int, tipo_item: str):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade
        self.tipo_item = tipo_item

    def calcular_total_do_item(self) -> float:
        return self.preco * self.quantidade

    def para_dicionario(self):
        return {
            'nome': self.nome,
            'p': self.preco,
            'q': self.quantidade,
            'tipo': self.tipo_item
        }