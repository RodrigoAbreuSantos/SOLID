import json
from datetime import datetime

from ..interfaces.pedidos_repository_interface import IRepositorioDePedidos
from ..repositories.database import ConexaoBancoDeDados



class RepositorioDePedidosSQLite(IRepositorioDePedidos):
    def __init__(self, nome_bd='loja.db'):
        self.nome_bd = nome_bd
        self._inicializar_tabela()

    def _inicializar_tabela(self):
        esquema_tabela = """CREATE TABLE IF NOT EXISTS ped (
            id INTEGER PRIMARY KEY,
            cli TEXT,
            itens TEXT,
            tot REAL,
            st TEXT,
            dt TEXT,
            tp TEXT
        )"""
        conexao_bd = ConexaoBancoDeDados(self.nome_bd)
        conexao_bd.criar_tabela_se_nao_existir(esquema_tabela)

    def adicionar_pedido(self, nome_cliente: str, itens: list, total: float, status: str, data_pedido: str, tipo_pedido: str) -> int:
        itens_str = json.dumps(itens)
        with ConexaoBancoDeDados(self.nome_bd) as cursor:
            cursor.execute(
                "INSERT INTO ped (cli, itens, tot, st, dt, tp) VALUES (?, ?, ?, ?, ?, ?)",
                (nome_cliente, itens_str, total, status, data_pedido, tipo_pedido)
            )
            return cursor.lastrowid

    def obter_pedido(self, id_pedido: int) -> dict:
        with ConexaoBancoDeDados(self.nome_bd) as cursor:
            cursor.execute("SELECT id, cli, itens, tot, st, dt, tp FROM ped WHERE id=?", (id_pedido,))
            registro = cursor.fetchone()
            if registro:
                return {
                    'id': registro[0],
                    'cli': registro[1],
                    'itens': json.loads(registro[2]),
                    'tot': registro[3],
                    'st': registro[4],
                    'dt': registro[5],
                    'tp': registro[6]
                }
            return None

    def atualizar_status_pedido(self, id_pedido: int, status: str):
        with ConexaoBancoDeDados(self.nome_bd) as cursor:
            cursor.execute("UPDATE ped SET st=? WHERE id=?", (status, id_pedido))

    def obter_pedidos_do_cliente(self, nome_cliente: str) -> list:
        with ConexaoBancoDeDados(self.nome_bd) as cursor:
            cursor.execute("SELECT id, cli, itens, tot, st, dt, tp FROM ped WHERE cli=?", (nome_cliente,))
            return [{
                'id': r[0],
                'cli': r[1],
                'itens': json.loads(r[2]),
                'tot': r[3],
                'st': r[4],
                'dt': r[5],
                'tp': r[6]
            } for r in cursor.fetchall()]

    def obter_todos_os_pedidos(self) -> list:
        with ConexaoBancoDeDados(self.nome_bd) as cursor:
            cursor.execute("SELECT id, cli, itens, tot, st, dt, tp FROM ped")
            return [{
                'id': r[0],
                'cli': r[1],
                'itens': json.loads(r[2]),
                'tot': r[3],
                'st': r[4],
                'dt': r[5],
                'tp': r[6]
            } for r in cursor.fetchall()]

    def obter_clientes_distintos(self) -> list:
        with ConexaoBancoDeDados(self.nome_bd) as cursor:
            cursor.execute("SELECT DISTINCT cli, tp FROM ped")
            return [{'cli': r[0], 'tp': r[1]} for r in cursor.fetchall()]