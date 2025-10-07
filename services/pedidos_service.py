from datetime import datetime
from typing import List, Dict

from ..interfaces.estoque_service_interface import IServicoDeEstoque
from ..interfaces.notificacao_service_interface import IServicoDeNotificacao
from ..interfaces.pedidos_repository_interface import IRepositorioDePedidos
from ..models.item_pedido import ItemPedido
from ..models.pedidos import Pedido
from ..strategies.estrategia_desconto_interface import IEstrategiaDeDesconto


class ServicoDePedidos:
    def __init__(
        self,
        repositorio_de_pedidos: IRepositorioDePedidos,
        servico_de_notificacao: IServicoDeNotificacao,
        servico_de_estoque: IServicoDeEstoque,
        estrategias_de_desconto: Dict[str, IEstrategiaDeDesconto]
    ):
        self.repositorio_de_pedidos = repositorio_de_pedidos
        self.servico_de_notificacao = servico_de_notificacao
        self.servico_de_estoque = servico_de_estoque
        self.estrategias_de_desconto = estrategias_de_desconto

    def adicionar_pedido(self, nome_cliente: str, dados_dos_itens: List[Dict], tipo_pedido: str) -> int | None:
        itens_do_pedido = [ItemPedido(item["nome"], item["p"], item["q"], item["tipo"]) for item in dados_dos_itens]
        
        if not self.servico_de_estoque.validar_estoque(dados_dos_itens):
            return None

        pedido = Pedido(nome_cliente, itens_do_pedido, tipo_pedido)
        
        # Aplica descontos no nível do item e calcula o total base
        estrategias_de_desconto_por_item = {
            'normal': self.estrategias_de_desconto.get('normal'),
            'desc10': self.estrategias_de_desconto.get('desc10'),
            'desc20': self.estrategias_de_desconto.get('desc20'),
        }
        pedido.calcular_total(estrategia_de_desconto=estrategias_de_desconto_por_item)

        # Aplica desconto VIP se aplicável
        if tipo_pedido == 'vip' and 'vip' in self.estrategias_de_desconto:
            pedido.total = self.estrategias_de_desconto['vip'].aplicar_desconto(pedido.total, 'vip')

        id_pedido = self.repositorio_de_pedidos.adicionar_pedido(
            pedido.nome_cliente,
            [item.para_dicionario() for item in pedido.itens],
            pedido.total,
            pedido.status,
            pedido.data_pedido,
            pedido.tipo_pedido
        )
        if id_pedido:
            self.servico_de_notificacao.enviar_email(
                pedido.nome_cliente, 
                "Pedido Recebido", 
                f"Seu pedido {id_pedido} foi recebido com sucesso! Total: R${pedido.total:.2f}"
            )
            print(f"Pedido {id_pedido} criado!")
        return id_pedido

    def atualizar_status_do_pedido(self, id_pedido: int, novo_status: str):
        dados_do_pedido = self.repositorio_de_pedidos.obter_pedido(id_pedido)
        if not dados_do_pedido:
            print("Pedido não encontrado para atualização de status.")
            return

        self.repositorio_de_pedidos.atualizar_status_pedido(id_pedido, novo_status)
        nome_cliente = dados_do_pedido["cli"]
        tipo_pedido = dados_do_pedido["tp"]
        total_pedido = dados_do_pedido["tot"]

        if novo_status == 'aprovado':
            self.servico_de_notificacao.enviar_email(nome_cliente, "Pedido Aprovado", f"Seu pedido {id_pedido} foi aprovado!")
            self.servico_de_notificacao.enviar_sms(nome_cliente, f"Seu pedido {id_pedido} foi aprovado!")
        elif novo_status == 'enviado':
            self.servico_de_notificacao.enviar_email(nome_cliente, "Pedido Enviado", f"Seu pedido {id_pedido} foi enviado!")
        elif novo_status == 'entregue':
            self.servico_de_notificacao.enviar_email(nome_cliente, "Pedido Entregue", f"Seu pedido {id_pedido} foi entregue!")
            self._registrar_pontos_fidelidade(nome_cliente, total_pedido, tipo_pedido)

    def _registrar_pontos_fidelidade(self, nome_cliente: str, total: float, tipo_pedido: str):
        pontos = int(total * 2) if tipo_pedido == 'vip' else int(total)
        print(f"Cliente {nome_cliente} ganhou {pontos} pontos!")
        # Em um sistema real, aqui haveria uma chamada para um serviço de fidelidade

    def obter_detalhes_do_pedido(self, id_pedido: int) -> dict:
        return self.repositorio_de_pedidos.obter_pedido(id_pedido)

    def calcular_total_gasto_do_cliente(self, nome_cliente: str) -> float:
        pedidos_do_cliente = self.repositorio_de_pedidos.obter_pedidos_do_cliente(nome_cliente)
        total_gasto = sum(pedido["tot"] for pedido in pedidos_do_cliente)
        return total_gasto

class ServicoDePedidosEspeciais(ServicoDePedidos):
    def adicionar_pedido(self, nome_cliente: str, dados_dos_itens: List[Dict], tipo_pedido: str) -> int | None:
        itens_do_pedido = [ItemPedido(item["nome"], item["p"], item["q"], item["tipo"]) for item in dados_dos_itens]
        
        if not self.servico_de_estoque.validar_estoque(dados_dos_itens):
            return None

        pedido = Pedido(nome_cliente, itens_do_pedido, tipo_pedido)
        
        estrategias_de_desconto_por_item = {
            'normal': self.estrategias_de_desconto.get('normal'),
            'desc10': self.estrategias_de_desconto.get('desc10'),
            'desc20': self.estrategias_de_desconto.get('desc20'),
        }
        pedido.calcular_total(
            estrategia_de_desconto=estrategias_de_desconto_por_item, 
            estrategia_taxa_especial=self.estrategias_de_desconto.get('special_tax')
        )

        id_pedido = self.repositorio_de_pedidos.adicionar_pedido(
            pedido.nome_cliente,
            [item.para_dicionario() for item in pedido.itens],
            pedido.total,
            pedido.status,
            pedido.data_pedido,
            pedido.tipo_pedido
        )
        if id_pedido:
            self.servico_de_notificacao.enviar_email(
                pedido.nome_cliente, 
                "Pedido Especial Recebido", 
                f"Seu pedido especial {id_pedido} foi recebido com sucesso! Total: R${pedido.total:.2f}"
            )
            print(f"Pedido especial {id_pedido} criado!")
        return id_pedido