from questao2.domain.entities.mensagem import Mensagem
from questao2.domain.entities.conversacao import Conversacao
from questao2.domain.services.i_chat_service import IChatService
from questao2.application.dtos.pergunta_dto import PerguntaDTO
from questao2.application.dtos.resposta_dto import RespostaDTO
from questao2.application.use_cases.processar_pergunta_use_case import ProcessarPerguntaUseCase
from questao2.infrastructure.langchain_chat_service import LangchainChatService
from questao2.presentation.chatbot_cli import ChatbotCLI
from questao2.presentation.chatbot_factory import ChatbotFactory


__all__ = [
    'Mensagem',
    'Conversacao',
    'IChatService',
    'PerguntaDTO',
    'RespostaDTO',
    'ProcessarPerguntaUseCase',
    'LangchainChatService',
    'ChatbotCLI',
    'ChatbotFactory'
]


def main():
    from questao2.main import main as new_main
    new_main()


if __name__ == "__main__":
    from dotenv import load_dotenv
    load_dotenv()
    
    main()


@dataclass
class PerguntaDTO:
    texto: str


@dataclass
class RespostaDTO:
    texto: str
    timestamp: datetime = field(default_factory=datetime.now)


class ProcessarPerguntaUseCase:
    def __init__(self, chat_service: IChatService, conversacao: Conversacao):
        self._chat_service = chat_service
        self._conversacao = conversacao
    
    def executar(self, pergunta_dto: PerguntaDTO) -> RespostaDTO:
        mensagem_usuario = Mensagem(
            conteudo=pergunta_dto.texto,
            tipo='user'
        )
        self._conversacao.adicionar_mensagem(mensagem_usuario)
        
        resposta_texto = self._chat_service.processar_pergunta(pergunta_dto.texto)
        
        mensagem_assistente = Mensagem(
            conteudo=resposta_texto,
            tipo='assistant'
        )
        self._conversacao.adicionar_mensagem(mensagem_assistente)
        
        return RespostaDTO(texto=resposta_texto)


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


class ChatbotCLI:
    def __init__(self, use_case: ProcessarPerguntaUseCase):
        self._use_case = use_case
    
    def exibir_cabecalho(self) -> None:
        print("=" * 80)
        print("QUESTÃO 2: CHATBOT DE PYTHON COM IA GENERATIVA")
        print("=" * 80)
        print("\n🤖 Chatbot especializado em Python")
        print("📚 Utilizando Langchain + OpenAI GPT")
        print("\nComandos:")
        print("  - Digite sua pergunta sobre Python")
        print("  - 'sair' ou 'exit' para encerrar")
        print("  - 'limpar' para resetar a conversação")
        print("\n" + "=" * 80 + "\n")
    
    def exibir_exemplos(self) -> None:
        print("💡 Exemplos de perguntas:")
        print("  - Como criar uma lista em Python?")
        print("  - Qual a diferença entre lista e tupla?")
        print("  - Como usar list comprehension?")
        print("  - O que são decoradores em Python?")
        print("  - Como trabalhar com arquivos em Python?")
        print("\n" + "-" * 80 + "\n")
    
    def executar(self) -> None:
        self.exibir_cabecalho()
        self.exibir_exemplos()
        
        while True:
            try:
                
                pergunta = input("👤 Você: ").strip()
                
                
                if pergunta.lower() in ['sair', 'exit', 'quit']:
                    print("\n👋 Encerrando chatbot. Até logo!")
                    break
                
                if pergunta.lower() in ['limpar', 'clear', 'reset']:
                    self._use_case._chat_service.resetar_conversacao()
                    print("\n🔄 Conversação resetada!\n")
                    continue
                
                if not pergunta:
                    continue
                
                
                dto = PerguntaDTO(texto=pergunta)
                resposta = self._use_case.executar(dto)
                
                
                print(f"\n🤖 Assistente: {resposta.texto}\n")
                print("-" * 80 + "\n")
                
            except KeyboardInterrupt:
                print("\n\n👋 Encerrando chatbot. Até logo!")
                break
            except Exception as e:
                print(f"\n❌ Erro: {str(e)}\n")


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


def main():
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key:
        print("❌ ERRO: OPENAI_API_KEY não configurada!")
        print("\nPara usar este chatbot:")
        print("1. Crie um arquivo .env na raiz do projeto")
        print("2. Adicione: OPENAI_API_KEY=sua_chave_aqui")
        print("3. Obtenha sua chave em: https://platform.openai.com/api-keys")
        return
    
    try:
        chatbot = ChatbotFactory.criar_chatbot(
            api_key=api_key,
            model_name="gpt-3.5-turbo"  
        )
        chatbot.executar()
    except Exception as e:
        print(f"❌ Erro ao inicializar chatbot: {e}")


if __name__ == "__main__":
    main()
