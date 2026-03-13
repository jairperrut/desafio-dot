import pytest
from datetime import datetime

from questao2.domain.entities.mensagem import Mensagem


class TestMensagem:
    
    def test_criar_mensagem_valida(self, mensagem_valida):
        mensagem = Mensagem(**mensagem_valida)
        
        assert mensagem.conteudo == mensagem_valida["conteudo"]
        assert mensagem.tipo == mensagem_valida["tipo"]
        assert isinstance(mensagem.timestamp, datetime)
    
    def test_mensagem_tipo_invalido(self, mensagem_valida):
        mensagem_valida["tipo"] = "invalido"
        
        with pytest.raises(ValueError, match="Tipo de mensagem deve ser"):
            Mensagem(**mensagem_valida)
    
    def test_mensagem_conteudo_vazio(self, mensagem_valida):
        mensagem_valida["conteudo"] = ""
        
        with pytest.raises(ValueError, match="não pode ser vazio"):
            Mensagem(**mensagem_valida)
    
    def test_tipos_validos(self):
        tipos_validos = ['user', 'assistant', 'system']
        
        for tipo in tipos_validos:
            mensagem = Mensagem(conteudo="Teste", tipo=tipo)
            assert mensagem.tipo == tipo
            assert mensagem.conteudo == "Teste"
    
    def test_mensagem_apenas_espacos_deve_falhar(self, mensagem_valida):
        mensagem_valida["conteudo"] = "   "
        
        with pytest.raises(ValueError, match="não pode ser vazio"):
            Mensagem(**mensagem_valida)
