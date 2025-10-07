from .estrategia_desconto_interface import IEstrategiaDeDesconto

class EstrategiaDescontoNormal(IEstrategiaDeDesconto):
    """Estratégia para itens sem desconto."""
    def aplicar_desconto(self, total: float, tipo_item: str) -> float:
        return total

class EstrategiaDescontoDezPorcento(IEstrategiaDeDesconto):
    """Estratégia para aplicar um desconto de 10%."""
    def aplicar_desconto(self, total: float, tipo_item: str) -> float:
        return total * 0.9

class EstrategiaDescontoVintePorcento(IEstrategiaDeDesconto):
    """Estratégia para aplicar um desconto de 20%."""
    def aplicar_desconto(self, total: float, tipo_item: str) -> float:
        return total * 0.8

class EstrategiaDescontoClienteVip(IEstrategiaDeDesconto):
    """Estratégia para aplicar o desconto de 5% para clientes VIP."""
    def aplicar_desconto(self, total: float, tipo_item: str) -> float:
        return total * 0.95

class EstrategiaTaxaPedidoEspecial(IEstrategiaDeDesconto):
    """Estratégia para aplicar a taxa de 15% em pedidos especiais."""
    def aplicar_desconto(self, total: float, tipo_item: str) -> float:
        return total * 1.15