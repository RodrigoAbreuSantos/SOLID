from abc import ABC, abstractmethod

class IEstrategiaDePagamento(ABC):
    @abstractmethod
    def processar(self, id_pedido: int, valor: float, repositorio_de_pedidos, servico_de_notificacao) -> bool:
        pass