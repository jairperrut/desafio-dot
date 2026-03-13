from questao2.domain.entities.conversacao import Conversacao
from questao2.application.use_cases.processar_pergunta_use_case import ProcessarPerguntaUseCase
from questao2.infrastructure.langchain_chat_service import LangchainChatService
from questao2.presentation.chatbot_cli import ChatbotCLI


class ChatbotFactory:
    @staticmethod
    def criar_chatbot(api_key: str, model_name: str = "gpt-3.5-turbo") -> ChatbotCLI:
        chat_service = LangchainChatService(api_key, model_name)
        
        conversacao = Conversacao(
            contexto="Assistente especializado em programação Python"
        )
        
        use_case = ProcessarPerguntaUseCase(chat_service, conversacao)
        
        cli = ChatbotCLI(use_case)
        
        return cli
