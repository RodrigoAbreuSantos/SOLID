from abc import ABC, abstractmethod

class IServicoDePagamento(ABC):
    @abstractmethod
    def processar_pagamento(self, id_pedido: int, metodo: str, valor: float) -> bool:
        pass