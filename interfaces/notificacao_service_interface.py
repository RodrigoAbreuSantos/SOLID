from abc import ABC, abstractmethod

class IServicoDeNotificacao(ABC):
    @abstractmethod
    def enviar_email(self, destinatario: str, assunto: str, mensagem: str):
        pass

    @abstractmethod
    def enviar_sms(self, destinatario: str, mensagem: str):
        pass