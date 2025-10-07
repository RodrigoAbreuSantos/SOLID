class Cliente:
    def __init__(self, nome: str, tipo_cliente: str):
        self.nome = nome
        self.tipo_cliente = tipo_cliente

    def para_dicionario(self):
        return {
            "nome": self.nome,
            "tipo": self.tipo_cliente
        }