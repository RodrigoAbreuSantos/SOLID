import sqlite3

class ConexaoBancoDeDados:
    def __init__(self, nome_bd='loja.db'):
        self.nome_bd = nome_bd
        self.conexao = None
        self.cursor = None

    def __enter__(self):
        self.conexao = sqlite3.connect(self.nome_bd)
        self.cursor = self.conexao.cursor()
        return self.cursor

    def __exit__(self, tipo_excecao, valor_excecao, traceback):
        if tipo_excecao is None:
            self.conexao.commit()
        else:
            self.conexao.rollback()
        self.conexao.close()

    def criar_tabela_se_nao_existir(self, esquema_tabela):
        with self as cursor:
            cursor.execute(esquema_tabela)