from datetime import datetime
from typing import List

from .item_pedido import ItemPedido

class Pedido:
    def __init__(self, nome_cliente: str, itens: List[ItemPedido], tipo_pedido: str, id_pedido: int = None, status: str = 'pendente', data_pedido: str = None, total: float = 0.0):
        self.id = id_pedido
        self.nome_cliente = nome_cliente
        self.itens = itens
        self.total = total
        self.status = status
        self.data_pedido = data_pedido if data_pedido else datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        self.tipo_pedido = tipo_pedido

    def calcular_total(self, estrategia_de_desconto=None, estrategia_taxa_especial=None) -> float:
        total_calculado = 0.0
        for item in self.itens:
            total_item = item.calcular_total_do_item()
            if estrategia_de_desconto:
                # Aplica descontos no nível do item, se aplicável
                if item.tipo_item == 'desc10':
                    total_item = estrategia_de_desconto['desc10'].aplicar_desconto(total_item, item.tipo_item)
                elif item.tipo_item == 'desc20':
                    total_item = estrategia_de_desconto['desc20'].aplicar_desconto(total_item, item.tipo_item)
                else:
                    total_item = estrategia_de_desconto['normal'].aplicar_desconto(total_item, item.tipo_item)
            total_calculado += total_item

        # Aplica descontos/taxas no nível do pedido
        if self.tipo_pedido == 'vip' and estrategia_de_desconto and 'vip' in estrategia_de_desconto:
            total_calculado = estrategia_de_desconto['vip'].aplicar_desconto(total_calculado, 'vip')
        
        # Taxa de pedido especial
        if estrategia_taxa_especial:
            total_calculado = estrategia_taxa_especial.aplicar_desconto(total_calculado, 'special')

        self.total = total_calculado
        return self.total

    def para_dicionario(self):
        return {
            'id': self.id,
            'cli': self.nome_cliente,
            'itens': [{'nome': item.nome, 'p': item.preco, 'q': item.quantidade, 'tipo': item.tipo_item} for item in self.itens],
            'tot': self.total,
            'st': self.status,
            'dt': self.data_pedido,
            'tp': self.tipo_pedido
        }

    @classmethod
    def de_dicionario(cls, dados: dict):
        itens = [ItemPedido(item['nome'], item['p'], item['q'], item['tipo']) for item in dados['itens']]
        return cls(
            id_pedido=dados['id'],
            nome_cliente=dados['cli'],
            itens=itens,
            total=dados['tot'],
            status=dados['st'],
            data_pedido=dados['dt'],
            tipo_pedido=dados['tp']
        )