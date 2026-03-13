from questao2.domain.entities.mensagem import Mensagem


class TestConversacao:
    
    def test_criar_conversacao_vazia(self, conversacao):
        assert len(conversacao.mensagens) == 0
        assert conversacao.contexto is not None
    
    def test_adicionar_mensagem(self, conversacao):
        mensagem = Mensagem(conteudo="Teste", tipo="user")
        
        conversacao.adicionar_mensagem(mensagem)
        
        assert len(conversacao.mensagens) == 1
        assert conversacao.mensagens[0] == mensagem
    
    def test_obter_historico(self, conversacao):
        conversacao.adicionar_mensagem(Mensagem("Pergunta 1", "user"))
        conversacao.adicionar_mensagem(Mensagem("Resposta 1", "assistant"))
        conversacao.adicionar_mensagem(Mensagem("Pergunta 2", "user"))
        
        historico = conversacao.obter_historico()
        
        assert len(historico) == 3
        assert historico[0]["tipo"] == "user"
        assert historico[1]["tipo"] == "assistant"
        assert historico[2]["tipo"] == "user"
        assert "Pergunta 1" in historico[0]["conteudo"]
        assert "Resposta 1" in historico[1]["conteudo"]
    
    def test_adicionar_multiplas_mensagens(self, conversacao):
        mensagens = [
            Mensagem("Msg 1", "user"),
            Mensagem("Msg 2", "assistant"),
            Mensagem("Msg 3", "user"),
            Mensagem("Msg 4", "assistant"),
        ]
        
        for msg in mensagens:
            conversacao.adicionar_mensagem(msg)
        
        assert len(conversacao.mensagens) == 4
        assert conversacao.mensagens[0].conteudo == "Msg 1"
        assert conversacao.mensagens[3].conteudo == "Msg 4"
