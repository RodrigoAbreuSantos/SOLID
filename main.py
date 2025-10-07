
from .repositories.pedidos_repository import RepositorioDePedidosSQLite
from .services.estoque_service import ServicoDeEstoqueSimples
from .services.notification_service import ServicoDeNotificacaoConsole
from .services.pagamentos_service import EstrategiaPagamentoBoleto, EstrategiaPagamentoCartao, EstrategiaPagamentoPix, ServicoDePagamento
from .services.pedidos_service import ServicoDePedidos, ServicoDePedidosEspeciais
from .services.relatorio_service import ServicoDeRelatorios
from .strategies.estrategia_desconto import EstrategiaDescontoClienteVip, EstrategiaDescontoDezPorcento, EstrategiaDescontoNormal, EstrategiaDescontoVintePorcento, EstrategiaTaxaPedidoEspecial


def main():
    # Inicialização das dependências
    repositorio_de_pedidos = RepositorioDePedidosSQLite()
    servico_de_notificacao = ServicoDeNotificacaoConsole()
    servico_de_estoque = ServicoDeEstoqueSimples()

    # Estratégias de desconto
    estrategias_de_desconto = {
        "normal": EstrategiaDescontoNormal(),
        "desc10": EstrategiaDescontoDezPorcento(),
        "desc20": EstrategiaDescontoVintePorcento(),
        "vip": EstrategiaDescontoClienteVip(),
        "special_tax": EstrategiaTaxaPedidoEspecial()
    }

    # Serviços
    servico_de_pedidos = ServicoDePedidos(
        repositorio_de_pedidos=repositorio_de_pedidos,
        servico_de_notificacao=servico_de_notificacao,
        servico_de_estoque=servico_de_estoque,
        estrategias_de_desconto=estrategias_de_desconto
    )
    
    servico_de_pedidos_especiais = ServicoDePedidosEspeciais(
        repositorio_de_pedidos=repositorio_de_pedidos,
        servico_de_notificacao=servico_de_notificacao,
        servico_de_estoque=servico_de_estoque,
        estrategias_de_desconto=estrategias_de_desconto
    )

    estrategias_de_pagamento = {
        "cartao": EstrategiaPagamentoCartao(),
        "pix": EstrategiaPagamentoPix(),
        "boleto": EstrategiaPagamentoBoleto()
    }
    servico_de_pagamento = ServicoDePagamento(
        repositorio_de_pedidos=repositorio_de_pedidos,
        servico_de_notificacao=servico_de_notificacao,
        estrategias_de_pagamento=estrategias_de_pagamento
    )

    servico_de_relatorios = ServicoDeRelatorios(repositorio_de_pedidos=repositorio_de_pedidos)

    # --- Exemplo de uso (similar ao original) ---

    # Pedido normal
    dados_itens1 = [
        {"nome": "produto1", "p": 100, "q": 2, "tipo": "normal"},
        {"nome": "produto2", "p": 50, "q": 1, "tipo": "desc10"}
    ]
    
    print("\n--- Processando Pedido Normal ---")
    id_pedido1 = servico_de_pedidos.adicionar_pedido("João Silva", dados_itens1, "normal")
    if id_pedido1:
        servico_de_pagamento.processar_pagamento(id_pedido1, "cartao", 250)
        servico_de_pedidos.atualizar_status_do_pedido(id_pedido1, "enviado")
        servico_de_pedidos.atualizar_status_do_pedido(id_pedido1, "entregue")

    # Pedido VIP (usando o serviço de pedidos especiais)
    dados_itens2 = [
        {"nome": "produto3", "p": 200, "q": 1, "tipo": "desc20"}
    ]
    
    print("\n--- Processando Pedido VIP (Especial) ---")
    id_pedido2 = servico_de_pedidos_especiais.adicionar_pedido("Maria Santos", dados_itens2, "vip")
    if id_pedido2:
        servico_de_pagamento.processar_pagamento(id_pedido2, "pix", 184.00)

    # Geração de relatórios
    print("\n--- Gerando Relatórios ---")
    servico_de_relatorios.gerar_relatorio_de_vendas()
    print()
    servico_de_relatorios.gerar_relatorio_de_clientes(servico_de_pedidos)

if __name__ == "__main__":
    main()