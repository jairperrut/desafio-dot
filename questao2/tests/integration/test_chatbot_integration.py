import pytest

from questao2.application.dtos.pergunta_dto import PerguntaDTO
from questao2.application.use_cases.processar_pergunta_use_case import ProcessarPerguntaUseCase
from questao2.domain.entities.mensagem import Mensagem


class TestIntegracaoChatbot:
    
    def test_fluxo_completo_pergunta_resposta(self, chat_service, conversacao):
        use_case = ProcessarPerguntaUseCase(chat_service, conversacao)
        pergunta = "Como criar uma lista em Python?"
        dto = PerguntaDTO(texto=pergunta)
        resposta = use_case.executar(dto)
        
        assert len(resposta.texto) > 0
        assert chat_service.perguntas_recebidas[0] == pergunta
        assert len(conversacao.mensagens) == 2
        
        assert conversacao.mensagens[0].tipo == "user"
        assert conversacao.mensagens[0].conteudo == pergunta
        assert conversacao.mensagens[1].tipo == "assistant"
        assert conversacao.mensagens[1].conteudo == resposta.texto
    
    def test_resetar_conversacao(self, chat_service, conversacao):
        use_case = ProcessarPerguntaUseCase(chat_service, conversacao)
        
        use_case.executar(PerguntaDTO(texto="Pergunta 1"))
        use_case.executar(PerguntaDTO(texto="Pergunta 2"))
        
        assert len(conversacao.mensagens) == 4
        assert len(chat_service.perguntas_recebidas) == 2
        
        chat_service.resetar_conversacao()
        
        assert len(chat_service.perguntas_recebidas) == 0
        assert len(chat_service.respostas) == 0
        assert len(conversacao.mensagens) == 4
    
    def test_conversacao_contextual_multiplas_interacoes(self, chat_service, conversacao):
        use_case = ProcessarPerguntaUseCase(chat_service, conversacao)
        
        perguntas_respostas = [
            ("Como criar lista?", "lista"),
            ("E tupla?", "tupla"),
            ("Qual diferença?", "diferença"),
        ]
        
        for pergunta, palavra_chave in perguntas_respostas:
            resposta = use_case.executar(PerguntaDTO(texto=pergunta))
            assert palavra_chave in resposta.texto.lower()
        
        historico = conversacao.obter_historico()
        assert len(historico) == 6  
        
        for i in range(0, 6, 2):
            assert historico[i]["tipo"] == "user"
            assert historico[i + 1]["tipo"] == "assistant"
    
    def test_validacao_entrada_vazia(self, chat_service, conversacao):
        use_case = ProcessarPerguntaUseCase(chat_service, conversacao)
        
        dto = PerguntaDTO(texto="   ")  
        
        with pytest.raises(ValueError, match="não pode ser vazio"):
            use_case.executar(dto)
        
        assert len(conversacao.mensagens) == 0
