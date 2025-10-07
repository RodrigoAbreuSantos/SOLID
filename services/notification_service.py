from ..interfaces.notificacao_service_interface import IServicoDeNotificacao

class ServicoDeNotificacaoConsole(IServicoDeNotificacao):
    def enviar_email(self, destinatario: str, assunto: str, mensagem: str):
        print(f"[EMAIL] Para: {destinatario}, Assunto: {assunto}, Mensagem: {mensagem}")

    def enviar_sms(self, destinatario: str, mensagem: str):
        print(f"[SMS] Para: {destinatario}, Mensagem: {mensagem}")