from abc import ABC, abstractmethod

class IRepositorioDePedidos(ABC):
    @abstractmethod
    def adicionar_pedido(self, nome_cliente: str, itens: list, total: float, status: str, data_pedido: str, tipo_pedido: str) -> int:
        pass

    @abstractmethod
    def obter_pedido(self, id_pedido: int) -> dict:
        pass

    @abstractmethod
    def atualizar_status_pedido(self, id_pedido: int, status: str):
        pass

    @abstractmethod
    def obter_pedidos_do_cliente(self, nome_cliente: str) -> list:
        pass

    @abstractmethod
    def obter_todos_os_pedidos(self) -> list:
        pass

    @abstractmethod
    def obter_clientes_distintos(self) -> list:
        pass

