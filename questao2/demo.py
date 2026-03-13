import os

from questao2.application.dtos.pergunta_dto import PerguntaDTO
from questao2.application.use_cases.processar_pergunta_use_case import ProcessarPerguntaUseCase
from questao2.domain.entities.conversacao import Conversacao
from questao2.infrastructure.langchain_chat_service import LangchainChatService


def demonstracao_simples():
    print("=" * 80)
    print("DEMONSTRAÇÃO DO CHATBOT DE PYTHON")
    print("=" * 80)
    print()
    
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("❌ Configure OPENAI_API_KEY no arquivo .env para executar a demonstração")
        return
    
    print("🔧 Inicializando chatbot...")
    chat_service = LangchainChatService(api_key, model_name="gpt-3.5-turbo")
    conversacao = Conversacao()
    use_case = ProcessarPerguntaUseCase(chat_service, conversacao)
    print("✅ Chatbot inicializado!\n")
    
    perguntas = [
        "Como criar uma lista em Python?",
        "Qual a diferença entre lista e tupla?",
        "Como usar list comprehension?",
        "O que são decoradores em Python?",
    ]
    
    for i, pergunta in enumerate(perguntas, 1):
        print(f"\n{'=' * 80}")
        print(f"EXEMPLO {i}")
        print('=' * 80)
        print(f"\n👤 Pergunta: {pergunta}")
        print()
        
        try:
            dto = PerguntaDTO(texto=pergunta)
            resposta = use_case.executar(dto)
            print(f"🤖 Resposta:\n{resposta.texto}")
        except Exception as e:
            print(f"❌ Erro: {e}")
    
    print(f"\n{'=' * 80}")
    print("HISTÓRICO DA CONVERSAÇÃO")
    print('=' * 80)
    historico = conversacao.obter_historico()
    print(f"\nTotal de mensagens: {len(historico)}")
    print(f"Perguntas feitas: {len(perguntas)}")


def exemplo_conversacao_contextual():
    """
    Demonstra como o chatbot mantém contexto entre perguntas
    """
    print("\n" + "=" * 80)
    print("EXEMPLO: CONVERSAÇÃO CONTEXTUAL")
    print("=" * 80)
    print("\nDemonstrando como o chatbot mantém contexto...")
    print()
    
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("❌ Configure OPENAI_API_KEY no arquivo .env")
        return
    
    chat_service = LangchainChatService(api_key)
    conversacao = Conversacao()
    use_case = ProcessarPerguntaUseCase(chat_service, conversacao)
    
    perguntas_contextuais = [
        "O que são listas em Python?",
        "Como adiciono um elemento nela?", 
        "E como removo?" 
    ]
    
    for pergunta in perguntas_contextuais:
        print(f"👤 Pergunta: {pergunta}")
        dto = PerguntaDTO(texto=pergunta)
        resposta = use_case.executar(dto)
        print(f"🤖 Resposta: {resposta.texto}\n")
        print("-" * 80 + "\n")


if __name__ == "__main__":
    demonstracao_simples()
    
    print("\n" + "=" * 80)
    print("✅ DEMONSTRAÇÃO CONCLUÍDA")
    print("=" * 80)
