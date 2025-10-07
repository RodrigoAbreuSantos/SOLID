
from ..interfaces.estoque_service_interface import IServicoDeEstoque


class ServicoDeEstoqueSimples(IServicoDeEstoque):
    
    def __init__(self):
        self.estoque = {
            'produto1': 100,
            'produto2': 50,
            'produto3': 75
        }

    def validar_estoque(self, itens: list) -> bool:
        for item in itens:
            nome_produto = item['nome']
            quantidade = item['q']
            
            if nome_produto not in self.estoque:
                print(f"Produto {nome_produto} não encontrado!")
                return False
                
            if self.estoque[nome_produto] < quantidade:
                print(f"Estoque insuficiente para {nome_produto}!")
                return False
                
        return True