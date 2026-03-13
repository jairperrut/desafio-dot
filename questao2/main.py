import os
from questao2.presentation.chatbot_factory import ChatbotFactory


def main():
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key:
        print("❌ ERRO: OPENAI_API_KEY não configurada!")
        print("\nCrie um arquivo .env com: OPENAI_API_KEY=sua_chave")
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
