from abc import ABC, abstractmethod


class IChatService(ABC):
    @abstractmethod
    def processar_pergunta(self, pergunta: str) -> str:
        pass
    
    @abstractmethod
    def resetar_conversacao(self) -> None:
        pass
