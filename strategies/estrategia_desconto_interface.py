
from abc import ABC, abstractmethod

class IEstrategiaDeDesconto(ABC):
    @abstractmethod
    def aplicar_desconto(self, total: float, item_type: str) -> float:
        pass

