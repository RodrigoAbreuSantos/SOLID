from abc import ABC, abstractmethod

class IServicoDeEstoque(ABC):
    @abstractmethod
    def validar_estoque(self, itens: list) -> bool:
        pass