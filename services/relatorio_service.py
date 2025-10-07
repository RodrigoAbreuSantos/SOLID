from ..interfaces.pedidos_repository_interface import IRepositorioDePedidos

class ServicoDeRelatorios:
    def __init__(self, repositorio_de_pedidos: IRepositorioDePedidos):
        self.repositorio_de_pedidos = repositorio_de_pedidos

    def gerar_relatorio_de_vendas(self):
        todos_os_pedidos = self.repositorio_de_pedidos.obter_todos_os_pedidos()
        print("=== RELATÓRIO DE VENDAS ===")
        total_geral = 0
        for pedido in todos_os_pedidos:
            print(f"Pedido #{pedido['id']} - Cliente: {pedido['cli']} - Total: R${pedido['tot']:.2f} - Status: {pedido['st']}")
            total_geral += pedido["tot"]
        print(f"Total Geral: R${total_geral:.2f}")
        
        with open("rel_vendas.txt", "w", encoding='utf-8') as f:
            f.write(f"Total de vendas: {total_geral}")

    def gerar_relatorio_de_clientes(self, servico_de_pedidos):
        clientes_distintos = self.repositorio_de_pedidos.obter_clientes_distintos()
        print("=== RELATÓRIO DE CLIENTES ===")
        
        linhas_relatorio = []
        for dados_cliente in clientes_distintos:
            nome_cliente = dados_cliente["cli"]
            tipo_cliente = dados_cliente["tp"]
            total_gasto = servico_de_pedidos.calcular_total_gasto_do_cliente(nome_cliente)
            
            linha_saida = f"Cliente: {nome_cliente} ({tipo_cliente}) - Total gasto: R${total_gasto:.2f}"
            print(linha_saida)
            linhas_relatorio.append(f"{nome_cliente},{tipo_cliente}\n")
        
        with open("rel_clientes.txt", "w", encoding='utf-8') as f:
            f.writelines(linhas_relatorio)