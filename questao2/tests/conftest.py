import pytest
from questao2.domain.entities.conversacao import Conversacao
from questao2.domain.services.i_chat_service import IChatService


class MockChatService(IChatService):
    
    def __init__(self):
        self.respostas = []
        self.perguntas_recebidas = []
    
    def processar_pergunta(self, pergunta: str) -> str:
        self.perguntas_recebidas.append(pergunta)
        
        if "lista" in pergunta.lower():
            resposta = "Uma lista em Python é criada usando colchetes: my_list = [1, 2, 3]"
        elif "tupla" in pergunta.lower():
            resposta = "Uma tupla em Python é criada usando parênteses: my_tuple = (1, 2, 3)"
        elif "diferença" in pergunta.lower():
            resposta = "A principal diferença é que listas são mutáveis e tuplas são imutáveis."
        else:
            resposta = f"Resposta mockada para: {pergunta}"
        
        self.respostas.append(resposta)
        return resposta
    
    def resetar_conversacao(self) -> None:
        self.respostas.clear()
        self.perguntas_recebidas.clear()


@pytest.fixture
def chat_service():
    return MockChatService()


@pytest.fixture
def conversacao():
    return Conversacao()


@pytest.fixture
def mensagem_valida():
    return {
        "conteudo": "Como criar uma lista em Python?",
        "tipo": "user"
    }
