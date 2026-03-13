import pytest

from questao2.application.dtos.pergunta_dto import PerguntaDTO
from questao2.application.use_cases.processar_pergunta_use_case import ProcessarPerguntaUseCase


class TestProcessarPerguntaUseCase:
    
    def test_processar_pergunta_sucesso(self, chat_service, conversacao):
        use_case = ProcessarPerguntaUseCase(chat_service, conversacao)
        
        dto = PerguntaDTO(texto="Como criar uma lista em Python?")
        resposta = use_case.executar(dto)
        
        assert resposta.texto is not None
        assert len(resposta.texto) > 0
        assert len(conversacao.mensagens) == 2
        assert "lista" in resposta.texto.lower()
        assert chat_service.perguntas_recebidas[0] == dto.texto
    
    def test_historico_apos_multiplas_perguntas(self, chat_service, conversacao):
        use_case = ProcessarPerguntaUseCase(chat_service, conversacao)
        
        perguntas = [
            "Como criar uma lista?",
            "E uma tupla?",
            "Qual a diferença?"
        ]
        
        for pergunta in perguntas:
            dto = PerguntaDTO(texto=pergunta)
            use_case.executar(dto)
        
        assert len(conversacao.mensagens) == 6
        assert len(chat_service.perguntas_recebidas) == 3
        
        historico = conversacao.obter_historico()
        perguntas_no_historico = [h for h in historico if h["tipo"] == "user"]
        assert len(perguntas_no_historico) == 3
    
    def test_contexto_mantido_cronologicamente(self, chat_service, conversacao):
        use_case = ProcessarPerguntaUseCase(chat_service, conversacao)
        
        use_case.executar(PerguntaDTO(texto="Primeira pergunta"))
        use_case.executar(PerguntaDTO(texto="Segunda pergunta"))
        
        historico = conversacao.obter_historico()
        
        assert len(historico) == 4
        assert historico[0]["tipo"] == "user"
        assert historico[1]["tipo"] == "assistant"
        assert historico[2]["tipo"] == "user"
        assert historico[3]["tipo"] == "assistant"
        
        assert "Primeira" in historico[0]["conteudo"]
        assert "Segunda" in historico[2]["conteudo"]
    
    def test_resposta_mockada_baseada_em_palavras_chave(self, chat_service, conversacao):
        use_case = ProcessarPerguntaUseCase(chat_service, conversacao)
        
        resposta_lista = use_case.executar(PerguntaDTO(texto="Como criar lista?"))
        assert "colchetes" in resposta_lista.texto.lower()
        
        resposta_tupla = use_case.executar(PerguntaDTO(texto="Como criar tupla?"))
        assert "parênteses" in resposta_tupla.texto.lower()
