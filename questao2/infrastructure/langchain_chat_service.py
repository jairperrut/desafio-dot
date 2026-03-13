from langchain.chat_models import ChatOpenAI
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory
from langchain.prompts import PromptTemplate

from questao2.domain.services.i_chat_service import IChatService


class LangchainChatService(IChatService):
    def __init__(self, api_key: str, model_name: str = "gpt-3.5-turbo"):
        self._api_key = api_key
        self._model_name = model_name
        self._setup_chain()
    
    def _setup_chain(self) -> None:
        self._llm = ChatOpenAI(
            openai_api_key=self._api_key,
            model_name=self._model_name,
            temperature=0.7,
            max_tokens=500
        )
        
        self._memory = ConversationBufferMemory(
            return_messages=True,
            memory_key="history"
        )
        template = """Você é um assistente especializado em programação Python.
Sua função é responder perguntas sobre Python de forma clara, educativa e detalhada.

Diretrizes:
- Forneça explicações claras e exemplos práticos
- Use formatação de código quando apropriado
- Se a pergunta não for sobre Python, redirecione gentilmente para o tópico
- Seja didático e explique conceitos passo a passo
- Inclua boas práticas quando relevante

Histórico da conversa:
{history}

Usuário: {input}
Assistente:"""
        
        prompt = PromptTemplate(
            input_variables=["history", "input"],
            template=template
        )
        
        self._conversation = ConversationChain(
            llm=self._llm,
            memory=self._memory,
            prompt=prompt,
            verbose=False
        )
    
    def processar_pergunta(self, pergunta: str) -> str:
        try:
            resposta = self._conversation.predict(input=pergunta)
            return resposta
        except Exception as e:
            return f"Erro ao processar pergunta: {str(e)}"
    
    def resetar_conversacao(self) -> None:
        self._memory.clear()
