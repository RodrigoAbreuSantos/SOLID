from ..interfaces.estrategia_pagamento_interface import IEstrategiaDePagamento
from ..interfaces.notificacao_service_interface import IServicoDeNotificacao
from ..interfaces.pagamento_service_interface import IServicoDePagamento
from ..interfaces.pedidos_repository_interface import IRepositorioDePedidos


class ServicoDePagamento(IServicoDePagamento):
    def __init__(self, repositorio_de_pedidos: IRepositorioDePedidos, servico_de_notificacao: IServicoDeNotificacao, estrategias_de_pagamento: dict):
        self.repositorio_de_pedidos = repositorio_de_pedidos
        self.servico_de_notificacao = servico_de_notificacao
        self.estrategias_de_pagamento = estrategias_de_pagamento

    def processar_pagamento(self, id_pedido: int, metodo: str, valor: float) -> bool:
        dados_do_pedido = self.repositorio_de_pedidos.obter_pedido(id_pedido)
        if not dados_do_pedido:
            print("Pedido não encontrado!")
            return False

        if valor < dados_do_pedido["tot"]:
            print("Valor insuficiente!")
            return False

        estrategia = self.estrategias_de_pagamento.get(metodo)
        if not estrategia:
            print("Método de pagamento inválido!")
            return False

        return estrategia.processar(id_pedido, valor, self.repositorio_de_pedidos, self.servico_de_notificacao)

class EstrategiaPagamentoCartao(IEstrategiaDePagamento):
    def processar(self, id_pedido: int, valor: float, repositorio_de_pedidos: IRepositorioDePedidos, servico_de_notificacao: IServicoDeNotificacao) -> bool:
        dados_do_pedido = repositorio_de_pedidos.obter_pedido(id_pedido)
        print("Processando pagamento com cartão...")
        print("Cartão validado!")
        repositorio_de_pedidos.atualizar_status_pedido(id_pedido, "aprovado")
        servico_de_notificacao.enviar_email(dados_do_pedido["cli"], "Pedido Aprovado", f"Seu pedido {id_pedido} foi aprovado via cartão!")
        servico_de_notificacao.enviar_sms(dados_do_pedido["cli"], f"Seu pedido {id_pedido} foi aprovado via cartão!")
        return True

class EstrategiaPagamentoPix(IEstrategiaDePagamento):
    def processar(self, id_pedido: int, valor: float, repositorio_de_pedidos: IRepositorioDePedidos, servico_de_notificacao: IServicoDeNotificacao) -> bool:
        dados_do_pedido = repositorio_de_pedidos.obter_pedido(id_pedido)
        print("Gerando QR Code PIX...")
        print("PIX recebido!")
        repositorio_de_pedidos.atualizar_status_pedido(id_pedido, "aprovado")
        servico_de_notificacao.enviar_email(dados_do_pedido["cli"], "Pedido Aprovado", f"Seu pedido {id_pedido} foi aprovado via PIX!")
        servico_de_notificacao.enviar_sms(dados_do_pedido["cli"], f"Seu pedido {id_pedido} foi aprovado via PIX!")
        return True

class EstrategiaPagamentoBoleto(IEstrategiaDePagamento):
    def processar(self, id_pedido: int, valor: float, repositorio_de_pedidos: IRepositorioDePedidos, servico_de_notificacao: IServicoDeNotificacao) -> bool:
        dados_do_pedido = repositorio_de_pedidos.obter_pedido(id_pedido)
        print("Gerando boleto...")
        print("Boleto gerado!")
        # Boleto não aprova automaticamente, status permanece pendente ou outro status inicial
        servico_de_notificacao.enviar_email(dados_do_pedido["cli"], "Boleto Gerado", f"Seu boleto para o pedido {id_pedido} foi gerado. Aguardando pagamento.")
        return True