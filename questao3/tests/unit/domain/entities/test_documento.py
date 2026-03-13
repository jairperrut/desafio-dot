import pytest

from questao3.domain.entities.documento import Documento


class TestDocumento:
    
    def test_criar_documento_valido(self, documento_valido):
        doc = Documento(**documento_valido)
        
        assert doc.id == documento_valido["id"]
        assert doc.conteudo == documento_valido["conteudo"]
        assert doc.metadados == documento_valido["metadados"]
    
    def test_documento_conteudo_vazio_deve_falhar(self, documento_valido):
        documento_valido["conteudo"] = ""
        
        with pytest.raises(ValueError, match="não pode ser vazio"):
            Documento(**documento_valido)
    
    def test_documento_sem_id_deve_falhar(self, documento_valido):
        documento_valido["id"] = ""
        
        with pytest.raises(ValueError, match="ID do documento é obrigatório"):
            Documento(**documento_valido)
    
    def test_documento_metadados_opcionais(self):
        doc = Documento(id="doc_001", conteudo="Teste sem metadados")
        
        assert doc.metadados == {}
        assert doc.id == "doc_001"
        assert doc.conteudo == "Teste sem metadados"
    
    def test_documento_conteudo_apenas_espacos_deve_falhar(self, documento_valido):
        documento_valido["conteudo"] = "   "
        
        with pytest.raises(ValueError, match="não pode ser vazio"):
            Documento(**documento_valido)
