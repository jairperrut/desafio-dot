from questao2.application.use_cases.processar_pergunta_use_case import ProcessarPerguntaUseCase
from questao2.application.dtos.pergunta_dto import PerguntaDTO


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
